import os
path="E:\\pp\\pp.txt"
if os.path.exists(path):
    print("Yes")
    print(os.path.dirname(path))
    print(os.path.basename(path))
else:
    print("Doesnt exist")