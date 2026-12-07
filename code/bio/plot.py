from matplotlib import pyplot
import numpy as np
import seaborn as sns; sns.set(style='white', color_codes=True)
import scipy.stats as stats
import shap

# ---------------------------------------------------------------------------
# All three functions below now accept an optional `save_path` argument.
# When you pass one (e.g. save_path='figures/regression.png'), the figure
# is saved at 400 DPI, suitable for journal submission, in addition to
# being shown on screen. Leave it as None to keep the old behavior
# (just pyplot.show(), nothing saved).
# ---------------------------------------------------------------------------

def plot_importance2(ct, model, label, n=25, save_path=None):
    columns = [c for c in ct.columns if ct[c].notnull().any()][:-1]
    ct1 = ct.drop(label, axis=1)
    importance = model.get_feature_importance()
    tuples = [(columns[i], v) for i, v in enumerate(importance)]
    tuples = sorted(tuples, key=lambda x: x[1], reverse=False)[:n]
    objects = [k for (k, v) in tuples]
    y_pos = np.arange(len(objects))
    values = [v for (k, v) in tuples]
    fig = pyplot.figure()
    pyplot.barh(y_pos, values, align='center')
    pyplot.yticks(y_pos, objects)
    pyplot.xlabel('score')
    title = f'{label} model feature importance'
    pyplot.title(title)
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches='tight')
    pyplot.show()


def plot_regression(y_pred, y_test, save_path=None, title='age group [65,80]'):
    lim = (y_pred.min(), y_pred.max())
    pyplot.figure()
    g = sns.jointplot(x=y_pred, y=y_test, xlim=lim, ylim=lim, kind='reg')
    g.set_axis_labels('Biological Age', 'Chronological Age')

    N = y_test.shape[0]
    #g.fig.suptitle('age group [65,80] (N=' + str(N) + ')')
    g.fig.suptitle(title + ' (N=' + str(N) + ')')
    r, p = stats.pearsonr(y_pred, y_test)
    g.ax_joint.annotate(f'$pearsonr = {r:.3f}, p = {p:.3f}$',
                    xy=(0.1, 0.9), xycoords='axes fraction',
                    ha='left', va='center',
                    bbox={'boxstyle': 'round', 'fc': 'powderblue', 'ec': 'navy'})
    g.ax_joint.plot(lim, lim, linestyle='--', color='red')
    if save_path:
        # sns.jointplot returns a JointGrid; its .fig is what needs saving
        g.fig.savefig(save_path, dpi=300, bbox_inches='tight')
    pyplot.show()


def plot_shap(X, X_orig, model, label, num_var=25, save_path=None, title='SHAP summary plot of age group [65,80]'):
    shap_values = shap.TreeExplainer(model).shap_values(X)
    fig = pyplot.figure()
    N = X_orig.shape[0]
    #title = f'SHAP summary plot of age group [65,80] (N=' + str(N) + ')'
    pyplot.title(title + ' (N=' + str(N) + ')')
    #pyplot.title(title)
    shap.summary_plot(shap_values, X_orig, max_display=num_var, show=False)
    if save_path:
        # shap.summary_plot draws onto the current figure
        pyplot.gcf().savefig(save_path, dpi=300, bbox_inches='tight')
    pyplot.show()
    return shap_values
