import json
movie={"movie_name":input("Enter movie name:"),"Release_date":int(input("Enter Release year of movie:")),"movie_result":input("movie result:")}
with open('basic.json','r') as f:
    data=json.load(f)
    data.append(movie)
    with open('basic.json','w') as f:
        json.dump(data,f,indent=4)
