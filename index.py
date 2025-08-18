records = []
def add_record(service, username, password):
    data = {
        "id": len(records) + 1,
        "service": service,
        "username": username,
        "password": password,
        "created_at": "",
        "updated_at": ""
    }
    records.append(data)
    
def list_records():
   if not records:
       print('no record found ')
   else :
       for item in records:
           
           disply_record = {k: v for k, v in item.items() if k !="password"}              
           print(disply_record)

def find_record(service =None , username =None) :
    found = False   
    for item in records:
        if service and username :
            condition = (item['service'] == service and item['username'] == username)
        elif service:
            condition = (item['service'] == service)
        elif username :
            condition = (item['username'] == username)
        else :
            condition = False 
        
        # اگر رکوردی مطابق شرط بود
        if condition :
            display_item = {k: v for k , v in item.items()  if k != "password" }
            print(display_item)
            found = True 
        if not found : 
            print('not found')    
# =========================
# این بخش اجرا میشه وقتی فایل رو run می‌کنی
if __name__ == "__main__":
    add_record("gmail", "ahmad", "1234")
    add_record("github", "reza", "abcd")
    
    print("\n📌 لیست رکوردها:")
    list_records()            