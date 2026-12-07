input_col_map = {
  'LBXMCHSI': 'MCH',  #LBXMCHSI - Mean cell hemoglobin (pg) (P_CBC)
  'LBDLYMNO': 'Lymphs (Absolute)',  #LBDLYMNO - Lymphocyte number (1000 cells/uL) (P_CBC)
  #'RIDAGEYR': 'PATIENT_AGE_YEARS',  #RIDAGEYR - Age in years at screening  (P_DEMO)
  'RIDAGEYR': 'Chronological Age',  #RIDAGEYR - Age in years at screening  (P_DEMO)
  'LBXPLTSI': 'Platelets',  #LBXPLTSI - Platelet count (1000 cells/uL)  (P_CBC)
  'LBDMONO': 'Monocytes(Absolute)',  # LBDMONO - Monocyte number (1000 cells/uL)  (P_CBC)
  'LBXSGB': 'Globulin, Total',  #LBXSGB - Globulin (g/dL)  (P_BIOPRO)
  'LBXRDW': 'RDW',  #LBXRDW - Red cell distribution width (%)  (P_CBC)
  ##'LBXTR': 'Triglycerides',
  'LBXSTR': 'Triglycerides',  #  LBXSTR - Triglycerides, refrig serum (mg/dL)  (P_BIOPRO)
  ##'LB2STR': 'Triglycerides',
  ##'LB2TR': 'Triglycerides',
  ##'LBXFER': 'Ferritin, Serum',     nNAHNES stopped collecting `Ferritin, Serum` in 2009
  ##'LB2FER': 'Ferritin, Serum',     NAHNES stopped collecting `Ferritin, Serum` in 2009
  ##'LBDFER': 'Ferritin, Serum',      NAHNES stopped collecting `Ferritin, Serum` in 2009
  ##'LBXTIB': 'Iron Bind.Cap.(TIBC)',   NAHNES stopped collecting`Iron Bind.Cap.(TIBC)` in 2005
  ##'LBDTIB': 'Iron Bind.Cap.(TIBC)',   NAHNES stopped collecting`Iron Bind.Cap.(TIBC)` in 2005
  'LBDEONO': 'Eos (Absolute)',  #LBDEONO - Eosinophils number (1000 cells/uL)   (P_CBC)
  'LBDBANO': 'Baso (Absolute)', #LBDBANO - Basophils number (1000 cells/uL)   (P_CBC)
  'LBXSAL': 'Albumin, Serum',  #LBXSAL - Albumin, refrigerated serum (g/dL)  (P_BIOPRO)
  'LBXSCR': 'Creatinine, Serum',   #LBXSCR - Creatinine, refrigerated serum (mg/dL)  (P_BIOPRO)
  ##'LBDSCR': 'Creatinine, Serum',     not in the 5 files
  'LBXSPH': 'Phosphorus, Serum',  #LBXSPH - Phosphorus (mg/dL)  (P_BIOPRO)
  ##'LBDSPH': 'Phosphorus, Serum',  not in the 5 files
  'LBDNENO': 'Neutrophils (Absolute)',  #LBDNENO - Segmented neutrophils num (1000 cell/uL)  (P_CBC)
  'LBXSGL': 'Glucose, Serum',  #LBXSGL - Glucose, refrigerated serum (mg/dL)  (P_BIOPRO)
  'LBXTC': 'Cholesterol, Total',   #LBXTC - Total Cholesterol (mg/dL)  (P_TCHOL)
  'LBXSIR': 'Iron, Serum',  #LBXSIR - Iron, refrigerated serum (ug/dL)  (P_BIOPRO)
  'LBXSCA': 'Calcium, Serum',  #LBXSCA - Total Calcium (mg/dL)  (P_BIOPRO)
  'LBXSCLSI': 'Chloride, Serum',  #LBXSCLSI - Chloride (mmol/L)  (P_BIOPRO)
  'LBXSLDSI': 'LDH',  # LBXSLDSI - Lactate Dehydrogenase (LDH) (IU/L)  (P_BIOPRO)
  ##'LB2SLDSI': 'LDH',   not in the 5 files
  'LBXSBU': 'BUN',   #LBXSBU - Blood Urea Nitrogen (mg/dL)  (P_BIOPRO)
  'LBXSASSI': 'AST (SGOT)',  #LBXSASSI - Aspartate Aminotransferase (AST) (U/L)   (P_BIOPRO)
  'LBXSATSI': 'ALT (SGPT)',  #LBXSATSI - Alanine Aminotransferase (ALT) (U/L)  (P_BIOPRO)
  'LBXSTB': 'Bilirubin, Total', #LBXSTB - Total Bilirubin (mg/dL)  (P_BIOPRO)
  ##'LB2STB': 'Bilirubin, Total',    not in the 5 files
  'LBXSNASI': 'Sodium, Serum',  #LBXSNASI - Sodium (mmol/L)  (P_BIOPRO)
  'LBXSUA': 'Uric Acid, Serum', #LBXSUA - Uric acid (mg/dL)  (P_BIOPRO)
  'LBXSAPSI': 'Alkaline Phosphatase, S',  #LBXSAPSI - Alkaline Phosphatase (ALP) (IU/L)   (P_BIOPRO)
  ##'LBDSAPSI':  'Alkaline Phosphatase, S',     not in the 5 files
  'LBXSGTSI': 'GGT',  #LBXSGTSI - Gamma Glutamyl Transferase (GGT) (IU/L)    (P_BIOPRO)
  'LBXSC3SI': 'Carbon Dioxide, Total',  #LBXSC3SI - Bicarbonate (mmol/L)    (P_BIOPRO)
  'LBDHDD': 'HDL-C',   # LBDHDD - Direct HDL-Cholesterol (mg/dL)  （P_HDL）
  ##'LBDHDL': 'HDL-C',  not in the 5 files
  ##'LBXHDD': 'HDL-C',   not in the 5 files
  'LBXHCT': 'Hematocrit',  #LBXHCT - Hematocrit (%)    （P_CBC）
  'LBXSKSI': 'Potassium, Serum',  #LBXSKSI - Potassium (mmol/L)   (P_BIOPRO)
  'LBXMC': 'MCHC',  #LBXMC - Mean Cell Hgb Conc. (g/dL) (P_CBC)
  'LBXMCVSI': 'MCV',  #LBXMCVSI - Mean cell volume (fL)   (P_CBC)
  #'RIAGENDR': 'PATIENT_GNDR',  #RIAGENDR - Gender  (P_DEMO)
  'RIAGENDR': 'Gender',  #RIAGENDR - Gender  (P_DEMO)
  'LBXRBCSI': 'RBC',   # Red blood cell count (million cells/uL) (P_CBC)
  'LBXHGB': 'Hemoglobin',  # LBXHGB - Hemoglobin (g/dL)   (P_CBC)
  #'LBDLDL': 'LDL-C',  # `LDL-C` is calculated using the Friedwald equation `LDL-C=TC-HDL-(TG/5)` so there's nothing can't be learned from these other markers.
  'LBXMPSI': 'MPV',  #LBXMPSI - Mean platelet volume (fL)    (P_CBC)
  # new columns
  'SLD010H': 'Workday sleep hours', # how much sleep {do you/does SP} usually get at night on weekdays or workdays? (2011-2012,2013-2014)
  'SLD012': 'Workday sleep hours', # Sleep hours - weekdays or workdays (P_SLQ)  (2015-2016,2017-2020)
  'SLQ050': 'had trouble sleeping', # Ever told doctor had trouble sleeping?
  #'SLD013': 'Weekend sleep hours', # Sleep hours - weekends (P_SLQ)  # NOT in 2015-2016
  'SMQ020': 'Smoke Or Not',  #Smoked at least 100 cigarettes in life (P_SMQ)
  'BMXBMI': 'Body Mass Index', # Body Mass Index (kg/m**2) (P_BMX)
  'PAQ650': 'Vigorous recreational activities', # In a typical week do any vigorous-intensity sports, fitness, or recreational activities that cause large increases in breathing or heart rate like running or basketball for at least 10 minutes continuously? (P_PAQ)
  'PAQ665': 'Moderate recreational activities',  # In a typical week do any moderate-intensity sports, fitness, or recreational activities that cause a small increase in breathing or heart rate such as brisk walking, bicycling, swimming, or volleyball for at least 10 minutes continuously? (P_PAQ)
  'PAD680': 'Minutes sedentary activity' # How much time {do you/does SP} usually spend sitting on a typical day? (P_PAQ)
}
included_markers = input_col_map.values()

output_col_map = {
    'YEAR': 'YEAR',
}

all_cols = set(output_col_map.keys()) | set(input_col_map.keys())
