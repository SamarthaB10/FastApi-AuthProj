import uvicorn #use uvicorn to run webserver 

#want to run api that is an app file, app folder and app = fast api  
#host = domain where it is running on, 0.0.0.0 = run it on any domain , 
# /docs endpoint specifies all end points that are there , /redoc is also there 
if __name__ == "__main__": 
    uvicorn.run("app.app:app", host = "0.0.0.0", port = 8000, reload= True)