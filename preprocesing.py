import re
import pandas as pd
def preprocess(data):
    pattern = "\[\d{2}/\d{2}/\d{2},\s\d{2}:\d{2}:\d{2}\]\s"
    msg = re.split(pattern, data)[1:]
    dates=re.findall(pattern,data)



    df = pd.DataFrame({
    "user_message": msg,
    "message_date": dates
    })

    df["message_date"] = df["message_date"].str.replace(r"[\[\]]", "", regex=True).str.strip()
    df["message_date"] = pd.to_datetime(df["message_date"], format="%d/%m/%y, %H:%M:%S")

    df.rename(columns={"message_date": "date"}, inplace=True)



    user=[]
    msg=[]
    for message in df["user_message"]:
        entry = re.split(r"(.*?):\s", message)[1:]
        # print(entry)
        if len(entry)==2:
            user.append(entry[0])
            msg.append(entry[1])
        else:
            user.append("group_notification")  # e.g. "Messages are end-to-end encrypted"
            msg.append(entry[0])

    df["user_message"]=msg
    df["user"]=user



    df["years"]=df["date"].dt.year
    df["month"]=df["date"].dt.month_name()
    df["day"]=df["date"].dt.day
    df["hour"]=df["date"].dt.hour
    df["minute"]=df["date"].dt.minute

    return df