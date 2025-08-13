import pandas as pd
import numpy as np

data={'name':['ragul','yuvasri','nanadan','Hana','Luca'],'age:'[19,19,18,23,28],'gender:'['male','female','female','female','male']}
df=pd.DataFrame(data)
print("Original data")
print(df)
df_dropped=df.dropna()
