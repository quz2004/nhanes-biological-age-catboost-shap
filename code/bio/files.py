from functools import reduce
import pandas as pd
import requests
import xport
from bio.columns import input_col_map, output_col_map, all_cols

NHANES_BASE_URL = 'https://wwwn.cdc.gov/Nchs/Nhanes/'
NHANES_SUFFIX = '.XPT'

input_files = {
   '2011-2012': [
    'CBC_G',
    'DEMO_G',
    'HDL_G',
    'BIOPRO_G',
    'TCHOL_G',
    # new files
    'SLQ_G', # Sleep Disorders
    'SMQ_G', # Smoking - Cigarette Use
    'BMX_G', # Body Measures
    'PAQ_G' # Physical Activity
    ],
    '2013-2014': [
    'CBC_H',
    'DEMO_H',
    'HDL_H',
    'BIOPRO_H',
    'TCHOL_H',
    # new files
    'SLQ_H', # Sleep Disorders
    'SMQ_H', # Smoking - Cigarette Use
    'BMX_H', # Body Measures
    'PAQ_H' # Physical Activity
    ],
    '2015-2016': [
    'CBC_I',
    'DEMO_I',
    'HDL_I',
    'BIOPRO_I',
    'TCHOL_I',
    # new files
    'SLQ_I', # Sleep Disorders
    'SMQ_I', # Smoking - Cigarette Use
    'BMX_I', # Body Measures
    'PAQ_I' # Physical Activity
    ],
    '2017-2018': [
	'P_CBC',   # Complete Blood Count with 5-Part Differential in Whole Blood  (14 variables)
	'P_DEMO',  # Demographic Variables and Sample Weights  (2 variables: Age, Gender)
	'P_HDL',  # Cholesterol - High - Density Lipoprotein (HDL)  (1 variable: HDL-C)
	'P_BIOPRO', # Standard Biochemistry Profile  (20 variables)
	'P_TCHOL', # Cholesterol - Total   (only one varaible Cholesterol, Total)
    # new files
    'P_SLQ', # Sleep Disorders (2 variable)
    'P_SMQ', # Smoking - Cigarette Use (1 variable)
    'P_BMX', # Body Measures (1 variable)
    'P_PAQ' # Physical Activity (3 variable)
    ]
}

def get_fname(fname):
    return f'{fname}{NHANES_SUFFIX}'

def download(datadir, input_files=input_files):
    for (year, files) in input_files.items():
        for fname in files:
            fname = get_fname(fname)
            ofname = datadir / fname
            if ofname.exists():
                print(f'Skipping {ofname} (file exists)')
            else:
                url = f'{NHANES_BASE_URL}{year}/{fname}'
                print(f'Downloading {url} to {ofname}')
                r = requests.get(url, stream=True)
                if r.status_code == 200:
                    with open(ofname, 'wb') as f:
                        f.write(r.content)
                else:
                    raise FileNotFoundError(f'{url}')
    print('Done')

def get_df(datadir, fname, key):
    fname = get_fname(fname)
    df = xport.to_dataframe(open(datadir / fname, 'rb'))
    df.set_index(key, inplace=True)
    df.drop(df.columns.difference(all_cols), axis=1, inplace=True)
    df.rename(columns={**input_col_map, **output_col_map}, inplace=True)
    return df

def join_input(datadir, year, key='SEQN'):
    dfs = [get_df(datadir, fname, key) for fname in input_files[year]]
    df = pd.concat(dfs, ignore_index=True, sort=False)
    df = reduce(lambda x, y: x.merge(y,
                                     left_index=True,
                                     right_index=True,
                                     how='outer',
                                     suffixes=('', '_y')),
				dfs)

    year = int(year.split('-')[0])
    df['YEAR'] = [year] * len(df)
    return df

def join_all(datadir):
    dfs = []
    included_markers = input_col_map.values()
    for year in sorted(input_files.keys(), reverse=True):
        df = join_input(datadir, year)
        dfs.append(df)
        print(f'Checking for missing columns in {year}... ', end='')
        diff = df.columns.symmetric_difference(included_markers).drop('YEAR')
        if len(diff) == 0:
            print('OK')
            continue
        print('\nMissing columns: {}'.format(', '.join([f'"{d}"' for d in diff])))
    print('Done')
    return pd.concat(dfs, ignore_index=True, sort=False)
