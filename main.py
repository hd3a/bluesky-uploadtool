import requests,magic,datetime,uuid

userdata={"username":input("username : "),"password":input("password")}

userdatas=requests.post("https://bsky.social/xrpc/com.atproto.server.createSession",json={"identifier": userdata["username"], "password": userdata["password"]},headers={"Content-Type": "application/json"}).json()

print(userdatas)

userdata["did"]=userdatas["did"]
userdata["jwt"]=userdatas["accessJwt"]
userdata["endpoint"]=userdatas["didDoc"]["service"][0]["serviceEndpoint"]

file_path=input("filepath : ")
target_file = open(file_path,"rb")
files = {"file": target_file.read()}
header={
     "Authorization":f"Bearer {userdata['jwt']}",
     "Content-Type":magic.from_file(file_path, mime=True)
    }

upload= requests.post("https://bsky.social/xrpc/com.atproto.repo.uploadBlob", data=files["file"], headers=header)

post_data = {
    "repo": userdata["did"],
    "collection": "wenwen.ai.akd",
    "record": {
        "$type": "wenwen.ai.akd",
        "text": f"file upload!{uuid.uuid4()}",
        "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "embed": {
            "$type": "blob",
            "images": [
                {
                    "alt": "uploaded via python",
                    "image":upload.json()["blob"]
                }
            ]
        }
    }
}
headers = {
    "Authorization": f"Bearer {userdata['jwt']}",
    "Content-Type": "application/json"
}

post = requests.post(
    "https://bsky.social/xrpc/com.atproto.repo.createRecord",
    headers=headers,
    json=post_data
)

print(post.json())

print(userdata["endpoint"]+"/xrpc/com.atproto.sync.getBlob?did="+userdata["did"]+"&cid="+upload.json()["blob"]["ref"]["$link"])



