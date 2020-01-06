import requests
import time
import json
import pymongo
from riotwatcher import RiotWatcher, ApiError
client = pymongo.MongoClient(
    "mongodb+srv://MehmetTURSUCU:Mehmet1994@mongo.report.gg/api?retryWrites=true&w=majority&authSource=admin")
db = client.api

b = db.Summoner.find_one({'searchname': '100TRyoma'})

watcher = RiotWatcher('RGAPI-0fa59054-724e-463b-b67d-20e9e09b52e2')

my_region = 'tr1'

def get_friends():
    current =  int(round(time.time() * 1000)) 
    for i in db.MatchReference.find():  
        
        next_cursor = -1
        count = 0
        region = 'oc1'
        userid = i['gameId']
        while True:
            url = 'https://' + region +'.api.riotgames.com/lol/match/v4/matches/' +  str(userid) + '?api_key=RGAPI-0fa59054-724e-463b-b67d-20e9e09b52e2'
            response = requests.get(url)
            print('try',response.status_code)
            if response.status_code == 200:
                parsed_data = response.json()
                next_cursor = parsed_data.get('next_cursor')
                millise =  int(round(time.time() * 1000))
                count +=1
                abc = (millise - current)
                print('veri eklendi:','count:',count,abc)
                if next_cursor == 0:
                    break
            elif response.status_code == 429:
                print('429')
            elif response.status_code >= 400 and response.status_code < 500:
                print('500')
                break
            else:
                print (response.status_code)
                time.sleep(3)
                continue
            friend_string = ','.join([str(friend) for friend in parsed_data])
            
            print(friend_string)
 
if __name__ == '__main__':
 get_friends()