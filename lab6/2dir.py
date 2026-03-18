import os
path="E:\\pp\\pp.txt"
if os.path.exists(path):
    print(True)
    print(os.access(path,os.R_OK))
    print(os.access(path,os.W_OK))
    print(os.access(path,os.X_OK))
else:
    print(False)
    
