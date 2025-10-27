import numpy as np
import pandas as pd

corr = df_no_object.corr().copy()
perc_cor_imp_matrix = corr.copy()

for col in corr.columns:
    col_corr = corr[col].copy()        
    col_corr.loc[col] = 0
    sum_corr = col_corr.sum()
    if sum_corr != 0:
        perc_cor_imp_matrix[col] = col_corr / sum_corr
    else:
        perc_cor_imp_matrix[col] = 0
np.fill_diagonal(perc_cor_imp_matrix.values, 0)

print(perc_cor_imp_matrix)
