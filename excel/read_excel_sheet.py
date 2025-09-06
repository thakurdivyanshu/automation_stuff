import json
import pandas as pd
 

with open('data.json','r') as f:
    data=json.load(f)

    
 
df=pd.json_normalize(data)
df.to_excel('sample.xlsx', index=False)

male_df=df[df['gender']=='Male']
female_df=df[df['gender']=='Female']

with pd.ExcelWriter('sample.xlsx') as w:
    male_df.to_excel(w,sheet_name='Male',index=False)
    female_df.to_excel(w,sheet_name='Female',index=False)

{
    "table_name1":[
        {
            'select account from table_name1':[
                {
                    "account":1
                },
                {
                    "account":2
                }
            ]
        },
        {
            'select name from table_name1':[
                {
                    "name":'ayush'
                },
                {
                    "account":'ashi'
                }
            ]
        }
    ],
    "table_name2":[
        {
            'select account from table_name2':[
                {
                    "account":3
                },
                {
                    "account":4
                }
            ]
        },
        {
            'select name from table_name3':[
                {
                    "name":'ayush'
                },
                {
                    "account":'ashi'
                }
            ]
        }
    ]
}

