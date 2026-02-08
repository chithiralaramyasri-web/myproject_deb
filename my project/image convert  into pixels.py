'''from PIL import image
import numpy as np
img=image.open("hanuman.jpg")
matrix=np.array(img)
print(matrix)
print("shape:",matrix.shape)'''

'''import re
t="iam learning a python"
p="python"
if re.search(p,t):
    print("matched")       given string prest in the string or not
else:
    print("not matched")'''

'''import re
text="age is 20"       match any string in the list
print(re.findall(r"\d",text))'''

import re
text="marks:78,98,35"
numbers=re.findall(r"\d+",text)
print(numbers)
 

