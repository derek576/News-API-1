import requests
import json 

import os 
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")


url = f"https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey={API_KEY}"

raw_response = requests.get(url)
#Sends get request to url and stores its response in the variable "raw_response"
response = raw_response.json()
# - raw_response.json() - converts the response from json format into a python object



print(f"\nStatus: {raw_response.status_code}")
#This line prints the status code of the response from the API. 

data = response.get("articles", [])
#This retrieves the key value of "articles" from the response and stores it in the variable "data", or if that doesn't work, stores an empty list(the value afer the ",") in the variable "data".

def default_print():
    for index, article in enumerate(data, start=1):
    #gets the index and content for each item in the variable "data" but starts at 1 so no article is labeled zero. 
        print(f"Article: {index}\n {article}")
        #prints the items' index and its content.

    

def clean_print():
    for index, article in enumerate(data, start = 1):
     #gets the index and content for each item in the variable "data" but starts at 1 so no article is labeled zero. 
        print(f"Article: {index}")
        #prints the items' index
        totalResults = response.get("totalResults", [])
        #gets value of the key "totalResults" and stores it in the variable "totalResults"
        #whatever is put after the comma in this line of code and the following is the default value that
        #will be returned to the variable if the thing before the comma(in this case the key "totalResults" is not found.

        source = article.get("source", [])
        author = article.get("author", [])
        title = article.get("title", [])
        description = article.get("description", [])
        url = article.get("url", [])
        urlToImage = article.get("urlToImage", [])
        publishedAt = article.get("publishedAt", [])
        content = article.get("content", [])
        
        print(f"Total Results: {totalResults}")
        #prints "Total Results" and then prints the value of the variable "totalResults"
        print(f"Source: {source}, ID: {id}, Author: {author}\n")
        #prints the value of the variable "source" and then the value of "id". the - \n - creates a new line to space things out from eachother.
        print(f"Published at: {publishedAt}\n")
        print(f"Title: {title}\n")
        print(f"Description: {description}\n")
        print(f"content: {content}\n")
        print(f"Url: {url}")
        print(f"Url To Image: {urlToImage}\n")

while True:
#Keep on looping until told to stop
    user_output_choice = input("Default or Organized output?: ").strip().lower()
    #Asks user if they would like their output to be default or organized.
    # - .strip() - strips off any whitespace in the users response for safety.
    # - .lower() - converts the users response to lowercase for safety.
    if user_output_choice == "default":
        default_print()
        break
    #if the user chose default output then call the "default_print()" function and then break out of the loop. 
    elif user_output_choice == "organized":
        clean_print()
        break
    #otherwise if the user chose organized output then call the "clean_print()" function and then break out of the loop. 
    else:
        print("Invalid choice")
    #otherwise print invalid choice.




