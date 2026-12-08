import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle
from asm import pd2prod, prod_name
name2pd = {}
for pd, pr in pd2prod.items(): name2pd.setdefault(prod_name.get(pr), []).append(pd)
pickle.dump(name2pd, open(str(V1STEP / 'name2pd.pkl'), 'wb')); print('products', len(name2pd))
