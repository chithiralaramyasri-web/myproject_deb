#import pandas as pd
#data=[10,20,30,40,90]
#b=pd.Series(data)    using sweries python
#print(b)

#import pandas as pd
#idx=['a','b','c','d','e','f']
#data=[1,2,3,4,5,6]
#sr1=pd.Series(data=data,index=idx)     list using create pandas using two vARAIABLES
#print(sr1)

#import pandas as pd
#dict={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6}
#sr1=pd.Series(dict)                dict using cretae pandas
#print(sr1)

#import pandas as pd
#dict={'a':1,'b':2,'c':3,'d':4,'e':5}
#sr1=pd.Series(dict,index=['a','b','c','f','a'])
#print(sr1)


#import pandas as pd
#sr1=pd.Series([1,2,3,4,5,5,6])
#print(sr1)

#import pandas as pd
#sr1=pd.Series([1,2,3,4,5,6],index=["shoes","shop","work","ship","kin","queen"])
#print(sr1)
#print("dimension of the series:",sr1.ndim)
#print("shape of the series:",sr1.shape)
#print("size of the Series:",sr1.size)
#print("datatype of ythes eries:",sr1.dtype)

#import pandas as pd
#sr1=pd.Series(['2',3,10])
#print(sr1)
#print(type(sr1.iloc[0]))
#print(type(sr1.iloc[1]))     iloc is the integer location and loc is the user defined location
#print(type(sr1.iloc[2]))

#import pandas as pd
#sr1=pd.Series([1,2,3,4,5,6],index=["shoes","shop","work","ship","kin","queen"])
#print(sr1.head(3))  # defaukt value is 5 and return fisrt n rows
#print(sr1.tail(3))   #return last n rows
#print(sr1.describe()) #display descriptive statstics of the data
#print(sr1.info())   #display genral summary of the data
#print(sr1.unique()) # dispay only unique values

#import pandas as pd
#sr1=pd.Series([1,2,3,4,5,6])
#sr2=pd.Series([2,3,4,5,6,])
#print(sr1+sr2)

#import pandas as pd
#dict={'a':1,'b':2,'c':3,'d':4,'e':5}
#sr1=pd.Series(dict,index=['a','b','c','f','a'])
#sr2=pd.Series([1,2,3,4,5,])
#print(sr1+sr2)
#sqseries=sr2.apply(lambda x:x**2)
#print(sqseries)
#mappedseries=sr2.map({1:"one",2:"two",3:"three",4:"four"})
#print(mappedseries)
#sortseries=sr1.sort_values(ascending=False)
#print(sortseries)
#print(sortseries.sort_values)
#b=sr1.isnull()
#print(b)
#c=sr1.isna()
#print(c)
#d=sr1.isnull().sum()
#print(d)
#g=(sr1[sr1.isnull()].index)
#print(g)
#exp=sr1+sr2
#print(exp)
#print(exp.isnull())
#print(exp[exp.isnull()].index)
#exp2=pd.Series({'a':1,'b':np.nan,'c':np.nan,'d':5})
#print(exp2)

#import pandas as pd
#a=pd.Series
#d={"a":10,"b":20,"c":30,"d":50,"e":60}
#a=pd.Series(d)
#li=[1,10,40,4,20,50]
#b=a[a.isin(li)]        #is in function
#print(b)

#import pandas as pd
#str_series=pd.Series(["apple","bananas","chwerry","date","strawberry"])
#print(str_series)
#a=(str_series[str_series.str.contains])
#print(a)                #contain function

#import pandas as pd
#dict={'name':['sunitha','divya','vani'],
      #"age":[19,18,27],
      #"salary":[10000,11000,22000],
      #"organisation":["metaa","google","apple"]}
#de=pd.DataFrame(dict)
#print(de)

#import pandas as pd
#dict1=pd.DataFrame({"name":["ramya","prasad","meghana","manoj"],"age":[19,25,18,23],"salary":[10000,100000,200000,250000],"org":["google","infosys","amazon","apple"]})
#print(dict1)      #cretae dataframes using dictionary

#import pandas as pd
#li=[["ramya",19,10000,"google"],["prasad",25,100000,"infosys"],["meghana",18,200000,"amazon"],["manoj",23,250000,"apple"]]
#cols=["name","age","salary","company"]
#idx=["emp1","emp2","emp3","emp4"]
#df_list=pd.DataFrame(li,columns = cols,index = idx)    #create dataframes using list
#print(df_list)


#import pandas as pd
#dfs=pd.read_csv("housing names")
#dfs=pd.read_excel('housing names")    this is also called a syntax of the excel file for csv file

import pandas as pd
data={"column_name":[5,15,8],"column1":[10,20,30],"column2":[100,200,300],"another_column":[25,35,45]}
df=pd.DataFrame(data)
print(df)
print(df["column_name"])
print(df.column1)
print(df[["column1","column2"]])
print(df["column1"])
print(df.iloc[0])
print(df.iloc[0:2])
print(df.iloc[[0,2]])       
print(df.iloc[[0,2],[1,2]])
print(df[df["column1"]>10])
print(df[df["column1"]>10][["another_column","column2"]])
value=df.loc[1,"column2"]
print(value)
value1=df.at[1,"column1"]
print(value1)
print(df.iloc[1:,2])
print(df.head(2))
print(df.tail(2))
print(df.info())
print(df.describe())
print(df.shape)
print(df.describe(include="object"))


