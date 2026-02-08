#import numpy as np;
#li=[10,20,30,50,70,80,80,78,90,66]
#print(li)
#a=np.array(li)       using reshape method
#print(a,type(a))
#b=a.reshape(5,2)
#print(b)

#import numpy as np;
#li=[10,20,30,50,70,80,80,78,90,66]
#print(li)
#a=np.array(li)      
#print(a,type(a))
#b=a.reshape(5,2)        using ndim method
#print(b,type(b))
#print("dimesnison of ndarrays=",b.ndim)

#import numpy as np;
#li=[10,20,30,50,70,80,80,78,90,66]
#print(li)
#a=np.array(li)      
#print(a,type(a))
#b=a.reshape(5,2)
#print(b)
#print("dimesnison of ndarrays=",b.ndim)
#b.shape=(10,1,1)                   three dimensional array
#print(b)

#import numpy as np;
#x=10
#a=np.array(x)
#print("content of the ndarray={} type={}".format(a,type(a)))
#print("dimension of the a:",a.ndim)
#print("datatype of a:",a.dtype)        all attributes in the array
#print("shape of a:",a.shape)

#import numpy as np;
#x="python"
#a=np.array(x)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)
#print("shape of the array:",a.shape)         string datatype im ndarray
#print("datata type of the array:",a.dtype)
#print("size of the array:",a.size)

#import numpy as np
#x=range(10,21,2)
#a=np.array(x)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)
#print("shape of the array:",a.shape)           range datatype in ndarray
#print("datata type of the array:",a.dtype)

#import numpy as np;
#x=[10,20,30,40,0,50,60,0,70]
#a=np.array(x,dtype=bool)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)
#a.shape=(3,3)
#print(a)                               list ty[e in the numpy
#print("dimension of the array:",a.ndim)
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)
#a.shape=(1,3,3) #3 dimensional
#print(a)

#import numpy as np
#c=([10,20,80,50],[60,70,70,90],[43,23,21,21],[98,76,56,43])
#print("val of x={} and type={}".format(c,type(c)))
#a=np.array(c)
#print("content of x={} and type={}".format(a,type(a)))    tuple inside the list
#print("dimension of the array:",a.ndim)
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)

#import  numpy as np
#x={10,20,30,40,50,60,70,80,90}
#a=np.array(x)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)             set type in numpy
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)

#import numpy as np
#s={1:"python",2:"java",3:"clanguage",4:"dsa"}
#a=np.array(s)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)        
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)

#import numpy as np
#a=np.arange(6).reshape(2,3)
#print(a,type(a))
#print("dimneison od the range:",a.ndim)
#print("shaope of the :",a.shape)
#print("size of the a:",a.size)

#import numpy as np
#a=np.arange(-10,-17,-1)
#print(a,type(a))

#import numpy as np
#a=np.arange(10,21,2)
#print(a,type(a))

#import numpy as np
#a=np.ones(6,dtype=np.int8)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)        
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)

#import numpy as np
#a=np.zeros(3,dtype=np.int64)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)        
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)

#import numpy as np
#a=np.zeros(12,dtype=np.int64).reshape(3,4)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)        
#print("shape of the array:",a.shape)        
#print("datata type of the array:",a.dtype)


#import numpy as np
#a=np.zeros((3,4),dtype=np.int64)
#print("content of x={} and type={}".format(a,type(a)))
#print("dimension of the array:",a.ndim)        
#print("shape of the array:",a.shape)        
#print("data type of the array:",a.dtype)

#import numpy as np
#a=np.full(4,8,dtype=np.int8)
#print(a)

#import numpy as np
#a=np.full((2,4),"kvr)
#(a)

#import numpy as np
#a=np.full((2,3,4),9,np.int8)   #full function
#print(a)

#import numpy as np
#a=np.linspace(1,10)
#(a)
#print("length of the object:",a.size)
#b=np.linspace(1,10,num=5,endpoint=False)
#print(b)
#c=np.linspace(1,10,retstep=True)
#print(c)
#d=np.identity(6,dtype=int)
#print(d)


#import numpy as  np
#a=np.eye(6,k=-1,dtype=int)
#print(a)

#import numpy as  np
#a=np.eye(6,k=-3,dtype=int)
#print(a)

#import numpy as  np
#a=np.eye(6,k=4,dtype=int)
#print(a)
#b=np.eye(5,4,dtype=int)
#print(b)
#c=np.eye(4,6,k=-1)
#print(c)

#import numpy as np
#a=np.eye(4,6,k=-1,dtype=int)
#print(a)

import numpy as np
a=np.array([10,20,30,40]).reshape(2,2)
b=np.array([1,2,3,4]).reshape(2,2)
print("matrix of a",a)
print("matrix of b",b)
c=np.hstack((a,b))
print(c)
d=np.vstack((a,b))
print(d)

import numpy as np
a=np.arange(3*3).reshape(3,3)
print(a,type(a))
e=np.diag(a)
print("princi[ple diagonal elements:",e)
