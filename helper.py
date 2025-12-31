from urlextract import URLExtract
extractor = URLExtract()
from wordcloud import WordCloud
wc=WordCloud()
import pandas as pd
from collections import Counter

def fetch_stats(selected_user,df):
    # if(selected_user=="All Users"):
    #     # 1. total msg
    #     total_msg=df.shape[0]

    #     # 2. total words
    #     words=[]
    #     for msg in df["user_message"]:
    #         words.extend(msg.split())
    #     total_words=len(words)

    #     return total_msg,total_words
    # else:
    #     new_df=df[df["user"]==selected_user]

    #     total_msg=new_df.shape[0]
        
    #     words=[]
    #     for msg in new_df["user_message"]:
    #         words.extend(msg.split())
    #     total_words=len(words)
    #     return total_msg,total_words


    if(selected_user!="All Users"):
        df=df[df["user"]==selected_user]
    total_msg=df.shape[0]
    words=[]
    for msg in df["user_message"]:
        words.extend(msg.split())
    total_words=len(words)


    new_df=df[  df["user_message"].str.contains("omitted")  ]
    total_media=new_df.shape[0]

    links = []
    for msg in df["user_message"]:
        links.extend(extractor.find_urls(msg))

    return total_msg,total_words,total_media,len(links)

def most_busy_users(df):
    busyuser_df=df["user"].value_counts().head()
    percent_df = round((df["user"].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={"count":"percent"})
    return busyuser_df, percent_df

def create_wordcloud(selected_user,df):
    if(selected_user!="All Users"):
        df=df[df["user"]==selected_user]
    img=wc.generate(df["user_message"].str.cat(sep=" "))
    return img

def most_common_words(selected_user,df): 
    if(selected_user!="All Users"):
        df=df[df["user"]==selected_user]
    temp=df[  df["user"]!="group_notification"  ]
    temp=temp[  ~temp["user_message"].str.contains("omitted") ]
    words=[]
    for msg in temp["user_message"]:
        words.extend(msg.split())
    most_common_words=pd.DataFrame(Counter(words).most_common(10),columns=["word","count"])
    return most_common_words
