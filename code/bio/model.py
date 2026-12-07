import operator
import numpy as np
import pandas as pd
pd.options.mode.chained_assignment = None  # default='warn'
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
#from xgboost import XGBRegressor
import catboost
from catboost import CatBoostRegressor
from eli5 import explain_prediction_df
from .plot import plot_importance2, plot_regression, plot_shap
from sklearn.model_selection import KFold
from catboost import Pool
import category_encoders as ce
# from eli5 import explain_prediction
# from eli5.formatters import format_as_dataframe, format_as_dataframes
# import eli5
from sklearn.model_selection import StratifiedKFold
import shap
import waterfall_chart
import matplotlib.pyplot as plt
import joblib


def get_ct(df, gender=None, age=None):
    '''Grab a copy and filter the preprocessed data'''
    ct = df.copy()
    if gender is not None:   # we just leave it here, but will not use this filter.
        ct = ct[ct['Gender'] == gender]  # filter data by gender
    if age is not None:  # this filter will help to get the data that we need. we need age>18
        ct = ct[ct['Chronological Age'] > age] # filter data by age
    return ct

def predict_and_plot(ct, m, cat_features,seed,num_var):
    mask = ct[m].notnull()  #m is label, Creating a boolean mask for non-null values in m
    dataset = ct[mask] #Filtering the DataFrame to include only rows where m is not null
    lim = (dataset[m].min(), dataset[m].max()) # find the minimum and maximum values in the specified column (m) of the DataFrame dataset. 
    Y = dataset[m].values #retrieve the values of the specified column (m) from the DataFrame dataset as a NumPy array
    X = dataset.drop(m, axis=1)
    #X_ = dataset.drop(m, 1)
    #X_ = dataset.drop(m, axis=1)
    #X = X_.values  #converting the DataFrame to a NumPy array
    # split data into train and test sets
    #seed = 123
    #test_size = 0.33
    test_size = 0.2
    X_train, X_test, y_train, y_test = train_test_split(X, Y,
        test_size=test_size, random_state=seed)
    
    #X_test_orig = X_test.copy()
    N_whole = dataset.shape[0]
    plt.hist(dataset[m], bins=20, color='skyblue', edgecolor='black')
    plt.xlabel('Chronological Age (Years)')
    plt.ylabel('Frequency')
    plt.title('Histogram of Chronological Age for age group [65,80) (N='+ str(N_whole) +')')
    plt.grid(True)
    plt.show() 
    
    y_train_df = pd.DataFrame(y_train,columns = [m])
    N_train = y_train_df.shape[0]
    plt.hist(y_train_df[m], bins=20, color='skyblue', edgecolor='black')
    plt.xlabel('Chronological Age (Years)')
    plt.ylabel('Frequency')
    plt.title('Histogram of Chronological Age for training dataset age group [65,80) (N=' + str(N_train) +')')
    plt.grid(True)
    plt.show() 

    # fit model with training data
    params = {'loss_function':'RMSE',
              'eval_metric':'RMSE',
              'verbose': False, #200,
              'random_seed': seed
             }
    # encode the categorical variables         
    encoder = ce.CatBoostEncoder( cols=cat_features)
    X_train_enc = encoder.fit_transform(X_train, y_train)
    X_test_enc = encoder.transform(X_test)   

    #X_train.loc[:, cat_features] = X_train_enc[cat_features]
    #X_test.loc[:, cat_features] = X_test_enc[cat_features]

    model = CatBoostRegressor(**params)
    model.fit(X_train_enc, y_train, # data to train on (required parameters, unless we provide X as a pool object, will be shown below)
          eval_set=(X_test_enc, y_test), # data to validate on
          use_best_model=True, # True if we don't want to save trees created after iteration with the best validation score
         )
    # make predictions for validation data
    y_pred = model.predict(X_test_enc)
    # evaluate predictions
    mse = mean_squared_error(y_test, y_pred)
    #plot_importance2(ct, model, m, num_var)
    plot_regression(y_pred, y_test)
    X_train_df=pd.DataFrame.from_records(X_train)
    X_train_enc_df = pd.DataFrame.from_records(X_train_enc)
    shapplot=plot_shap(X_train_enc_df, X_train_df, model, m, num_var)
    shap_values = shapplot
    return (X_test, y_test, y_pred,model,mse,encoder, X_test_enc, shap_values, X_train_df, X_train_enc_df) 



def create_label(ct, marker, label, limit, op=operator.ge):
    # ge(a, b) is equivalent to a >= b
    ct[label] = op(ct[marker], limit)
    #ct.drop(marker, 1, inplace=True)
    ct.drop(marker, axis=1, inplace=True)  # drop previous marker/target

def drop_all_but_in_included(ct, label, included_markers):
    # drop the columns not included in included_markers along with the label column from the DataFrame ct.
    ct.drop(set(ct.columns).difference(list(included_markers) + [label,]),
            axis=1, inplace=True)  
def predict_one(ct, marker, label, included_markers, cat_features,seed,num_var,regression=False):
    # only get the columns that need included and label
    # included_markers is in column.py
    drop_all_but_in_included(ct, label, included_markers)
    return predict_and_plot(ct, label, cat_features,seed,num_var)

class ModelConfig(object):
    def __init__(self, marker, label, cat_features, seed, num_var, 
                 limit=None, op=None, gender=None,
                 low=None, high=None, default=True,
                 regression=False, age=None, absolute=False, excluded=None):
        self.marker = marker  # 'PATIENT_AGE_YEARS', here it is mean the target
        self.label = label  #target
        self.cat_features = cat_features
        self.seed = seed
        self.num_var = num_var
        self.limit = limit
        self.op = op
        self.gender = gender
        self.age = age
        self.low = low
        self.high = high
        self.model = None
        self.ct = None
        self.columns = None
        self.default = default
        self.regression = regression
        self.absolute = absolute
        self.excluded = set(excluded) if excluded is not None else set()
        self.pdp = {}
        #self.df = df

    def get_training(self, get_ct):  # no need
        ct = get_ct(gender=self.gender, age=self.age)  # filter data by gender and age
        ct = ct[np.isfinite(ct[self.marker])]  
        #numpy.isfinite() function tests element-wise whether it is finite or not(not infinity or not Not a Number) 
        #and return the result as a boolean array
        #marker is target. make sure the target is available
        ct.dropna(axis=1, how='all', inplace=True)  #columns in ct where all values are missing (NaN) will be dropped.
        # axis=1, or ‘columns’ : Drop columns which contain missing value.
        # how = ‘all’ : If all values are NA, drop that row or column.
        # inplace=True: modify the DataFrame, not creating a new one
        if self.regression:  # if regression = True, only focus on here now.
            ct[self.label] = ct[self.marker]  #label column equal to the target name
            ct.drop(self.marker, axis=1, inplace=True)  # remove the target column
        elif self.low is None or self.high is None:  # create a new label column based on limit
            create_label(ct, self.marker, self.label, self.limit, op=self.op)
        #else:  # i did not look into this. will not use this because we care regression
        #    ct[self.label] = self.default
        #    for (markers, op) in zip((self.high, self.low), (operator.gt, operator.lt)):
        #        for (m, how) in markers.items():
        #            limit = how if self.absolute else get_range(ct, m, how)  # issue: get_range not defined
        #            print('{} ({}), limit: {}'.format(m, how, limit))
        #            ct[self.label] = self.op(ct[self.label], op(ct[m], limit))
        #for (n, c) in ct.items(): fix_missing(ct, c, n, {})
        self.ct = ct

    def fit(self, included_markers, get_ct):
        im = list(set(included_markers) - self.excluded)  # we can ignore some columns when fit
        self.get_training(get_ct)  # get the data with label column
        ct = self.ct
        #print(self.ct[self.label].value_counts())
        # 
        #self.ct = get_ct(gender=self.gender, age=self.age)
        #ct = self.ct
        (self.X_test, self.y_test,
         self.y_pred, self.model, self.mse, self.encoder, self.X_test_enc, self.shap_values, self.X_train_orig, self.X_train_enc) = predict_one(ct, self.marker, self.label,
            im, self.cat_features, self.seed, self.num_var, regression=self.regression)
        #self.columns = [c for c in ct.columns if ct[c].notnull().any()][:-1]
        ct3 = ct.drop(self.label, axis=1)
        self.columns = ct3.columns
        #self.columns = ct.columns[:-1]

    def build_input(self, data):  # Return the DataFrame with columns in the original order. No label
        # XGBoost won't use a column if it only contains NaN
        columns = self.columns
        data_d = {}
        for c in columns:
            data_d[c] = [data.get(c, np.NaN)]
        return pd.DataFrame(data=data_d)[columns]

    def predict(self, data):
        X = self.build_input(data)
        X_enc = self.encoder.transform(X)
        #cat_features = ['PATIENT_GNDR','Smoke Or Not','Vigorous recreational activities','Moderate recreational activities']
        cat_features = self.cat_features
        X.loc[:, cat_features] = X_enc[cat_features]
        result = self.model.predict(X.values)[0]  # This is likely used to extract the prediction for the first sample in the input data.
        if self.regression:
            return result
        return np.clip(result, 0, 1)  # will contain the same values as result, but any values less than 0 will be replaced by 0, and any values greater than 1 will be replaced by 1.

    
    def explain(self, data, max_display = 10, save_path_shap=None, save_path_all=None, save_path_top9=None,
            all_fig_ylim=None,
            all_fig_height=36,
            label_offset=None):
        data = self.build_input(data)
        data_enc = self.encoder.transform(data)
        #cat_features = ['PATIENT_GNDR','Smoke Or Not','Vigorous recreational activities','Moderate recreational activities']
        cat_features = self.cat_features
        data.loc[:, cat_features] = data_enc[cat_features]
        X = data.iloc[[0]].values
        #return X
        feature_names = [c for c in data.columns]
        explainer = shap.TreeExplainer(self.model)
        shap_values = explainer.shap_values(X)
        #return shap_values,explainer,feature_names,X
        shap.initjs()
        plt.figure()
        shap.waterfall_plot(shap.Explanation(values=shap_values[0],
                                      base_values=explainer.expected_value,
                                      data=X[0],
                                      feature_names=feature_names)
                                      ,max_display=max_display
                                      ,show=False
                                      )
        if save_path_shap:
            plt.gcf().savefig(save_path_shap, dpi=300, bbox_inches='tight')
        plt.show()

        base_value = explainer.expected_value.item()
        df_all=pd.DataFrame({'feature': feature_names, 'SHAP': shap_values[0]})
        df1=df_all.sort_values(by='SHAP', ascending=False)
        new_row = pd.DataFrame({'feature': ['base value'], 'SHAP': [base_value]})
        df1 = pd.concat([new_row, df1], ignore_index=True)
        # Plot the explanation as a waterfall chart
        #plt.figure(figsize=(18, 12))
        plt.figure()
        fig = waterfall_chart.plot(df1['feature'], df1['SHAP'], 
                     rotation_value=90, 
                     #figsize=(12, 8), 
                     Title='Biological Age',
                     green_color='#33a02c',
                     red_color='#e31a1c',
                     blue_color='#1f78b4')                                         
        #plt.xticks(fontsize=6)
        #plt.yticks(fontsize=6)
        # Adjust font size of the individual bar labels
        #ax = plt.gca()  # Get current axis
        #for text in ax.texts:
        #  text.set_fontsize(5)  # Change to your desired font size
        ax = plt.gca()
        n_total = len(df1) + 1
        colored_bars = ax.patches[n_total:]

        # Automatically adjust the distance between bar labels and bars
        y_range = ax.get_ylim()[1] - ax.get_ylim()[0]
        if label_offset is None:
           small_offset = y_range * 0.015
        else:
           small_offset = label_offset
        #small_offset = y_range * 0.015

        bar_by_x = {
            round(bar.get_x() + bar.get_width()/2, 3): bar
            for bar in colored_bars
        }

        for text in ax.texts:
            x, _ = text.get_position()
            closest_x = min(bar_by_x.keys(), key=lambda bx: abs(bx - x))
            bar = bar_by_x[closest_x]

            height = bar.get_height()
            top = bar.get_y() + height

            y_new = top + small_offset if height >= 0 else top - small_offset

            text.set_position((x, y_new))
            text.set_clip_on(False)

        n_bars = len(df1) + 1


        #fig_width = max(18, n_bars * 0.45)
        #plt.gcf().set_size_inches(fig_width, 36)  # 高度参数36~60之间，先用48，可以自己再调
        #plt.ylim(35, 71)  # y轴从35到70岁

        fig_width = max(18, n_bars * 0.45)
        fig = plt.gcf()
        fig.set_size_inches(fig_width, all_fig_height)

        if all_fig_ylim is not None:
          fig.axes[0].set_ylim(*all_fig_ylim)

        if save_path_all:
            fig.savefig(save_path_all, dpi=300, bbox_inches='tight')
        plt.show()
        # add a column abs_value
        df_all['abs_value'] = df_all['SHAP'].abs()
        # Sort by absolute value and get the top 9
        df2 = df_all.nlargest(max_display-1, 'abs_value')
        df2=df2.sort_values(by='SHAP', ascending=False)
        # sum of SHAP of all the rows and top 9, get sum SHAP of remaining
        df_all_SHAP = df_all['SHAP'].sum()
        df2_SHAP = df2['SHAP'].sum()
        other_sum = df_all_SHAP - df2_SHAP
        remaining_num = df_all.shape[0]- (max_display-1)
        new_row_name = str(remaining_num) + ' other features'
        new_row2 = pd.DataFrame({'feature': [new_row_name], 'SHAP': [other_sum], 'abs_value': [np.abs(other_sum)]})
        df2 = pd.concat([df2,new_row2], ignore_index=True) 
        df2 = df2.sort_values(by='SHAP', ascending=False)
        df2 = pd.concat([new_row, df2], ignore_index=True)
        # Plot the explanation as a waterfall chart
        plt.figure()
        fig2 = waterfall_chart.plot(df2['feature'], df2['SHAP'], 
                     rotation_value=90, 
                     #figsize=(12, 8), 
                     Title='Biological Age',
                     green_color='#33a02c',
                     red_color='#e31a1c',
                     blue_color='#1f78b4',
                     formatting='{:,.2f}')
        if save_path_top9:
            fig2.savefig(save_path_top9, dpi=300, bbox_inches='tight')  
        plt.show()    

    def save(self, path):
        """Save the full trained object (model, encoder, columns, cat_features, etc.) to one file."""
        joblib.dump(self, path)
        print(f"已保存整个模型对象到: {path}")

    @staticmethod
    def load(path):
        """Load a previously saved ModelConfig object."""
        obj = joblib.load(path)
        print(f"已从 {path} 加载模型对象")
        return obj        
