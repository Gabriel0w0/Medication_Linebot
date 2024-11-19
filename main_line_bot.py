from flask import Flask
app = (Flask(__name__))

import add_event,open_fda,json,event_jsonwriter,text_recognition,medicine_check,mealtime_jsonwriter,timecheck,os,requests
from flask import request,abort
from linebot import LineBotApi,WebhookHandler
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent,TextSendMessage,FlexSendMessage,TemplateSendMessage,CarouselTemplate

line_bot_api = LineBotApi('')
handler = WebhookHandler('')

flag = False
drugname = ""
breakfast_time = "08:00"
lunch_time = "12:00"
dinner_time = "18:00"

@app.route("/autosend")
def autosend():
  line_bot_api = LineBotApi('')
  try:
    msg = request.args.get('msg')
    userId = request.args.get('userId')
    if msg != None and userId !=None:
        line_bot_api.push_message(userId, TextSendMessage(text=msg))
        return msg
    else:
        return 'OK'
  except:
    print('error')
@app.route('/callback',methods=['POST'])
def callback(): #記得在網址列後加入/callback
    global flag
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body,signature)
        json_data = json.loads(body)
        #print("len:",len(json_data['events'])) #確認是否為有效events
        if(len(json_data['events'])>0 and json_data['events'][0]['type']=='postback'):
                print(json_data)
                if(json_data['events'][0]['postback']['data']=='breakfast'or json_data['events'][0]['postback']['data']=='lunch' or json_data['events'][0]['postback']['data']=='dinner'):
                    meal_type = json_data['events'][0]['postback']['data'] 
                    meal_time = json_data['events'][0]['postback']['params']['time']
                    mealtime_json_writer(json_data['events'][0]['source']['userId'],meal_type,meal_time)
                    print("%10s %s"%(meal_type , meal_time))
                elif(json_data['events'][0]['postback']['data']=='bt_cancel'):
                    if(flag==True):
                        flag=False
                        line_bot_api.reply_message(json_data['events'][0]['replyToken'],TextSendMessage(text="好的已取消!")) 
                    else:
                        line_bot_api.reply_message(json_data['events'][0]['replyToken'],TextSendMessage(text="無效操作!")) 
                else:
                    event_jsonwriter.delete(json_data['events'][0]['source']['userId'],json_data['events'][0]['postback']['data'],"function\\medication_records.json")
                    print(json_data['events'][0])
                    line_bot_api.reply_message(json_data['events'][0]['replyToken'],TextSendMessage(text="已刪除!"))  
    except InvalidSignatureError:
        abort(400)
    return 'OK'    
@handler.add(MessageEvent)
def handle_message(event):
    global flag,breakfast_time,lunch_time,dinner_time,drugname
    if (event.message.type == "text"):
        result = ""
        user_id = event.source.user_id
        #print(event) #確認event資訊用 =w=
        if(event.message.text=='新增提醒'):
            if(flag==False):
                result = "請輸入您要加入提醒的藥物名稱:(再按一次取消操作)"
                flag = True
            else:
                result = "操作已取消!"
                flag = False
            line_bot_api.reply_message(event.reply_token,TextSendMessage(text=result))  
        elif(event.message.text=='藥物查詢'):
            result = "直接傳送完整的英文藥名就可以了!"
            line_bot_api.reply_message(event.reply_token,TextSendMessage(text=result))  
        elif(event.message.text=='紀錄查詢'):
            records = add_event.add(user_id,"function\\medication_records.json")
            if(len(records)>0):
                line_bot_api.push_message(user_id, TemplateSendMessage(
                alt_text='CarouselTemplate',
                template=CarouselTemplate(
                    columns=records
                )))
            else:
                line_bot_api.reply_message(event.reply_token,TextSendMessage(text='不好意思，您還沒有輸入任何資訊喔!'))  
        elif(event.message.text=='時段安排'):
                line_bot_api.reply_message(event.reply_token,TextSendMessage(text='設定各個時段的用藥時間吧!'))   
                FlexMessage = json.load(open('function\\remind.json','r',encoding='utf-8'))
                line_bot_api.push_message(user_id, FlexSendMessage(alt_text='remind',contents=FlexMessage))          
        else:
            if(flag==False): #查詢模式
                print("test:",event.message.text,sep="///")
                result = open_fda.send_info(event.message.text)
                line_bot_api.reply_message(event.reply_token,TextSendMessage(text=result))
            else:
                if(event.message.text=='早餐'):
                    flag=False
                    if(timecheck.check(user_id,"breakfast","function\\mealtime_records.json")!="NONE"):
                        breakfast_time = timecheck.check(user_id,"breakfast","function\\mealtime_records.json")
                    else:
                        breakfast_time = "08:00"
                    if(event_json_writer(breakfast_time,user_id,drugname)):
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='不好意思，您輸入了重複的資訊\n或是您已輸入超過9筆的資訊!'))   
                    else:
                        print(type(breakfast_time))
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='好的，已幫您設定早餐時段的提醒'))   
                elif(event.message.text=='午餐'):
                    flag=False
                    if(timecheck.check(user_id,"lunch","function\\mealtime_records.json")!="NONE"):
                        lunch_time = timecheck.check(user_id,"lunch","function\\mealtime_records.json")
                    else:
                        lunch_time = "12:00"
                    if(event_json_writer(lunch_time,user_id,drugname)):
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='不好意思，您輸入了重複的資訊喔!\n或是您已輸入超過9筆的資訊'))   
                    else:
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='好的，已幫您設定午餐時段的提醒'))    
                elif(event.message.text=='晚餐'):
                    flag=False
                    if(timecheck.check(user_id,"dinner","function\\mealtime_records.json")!="NONE"):
                        dinner_time = timecheck.check(user_id,"dinner","function\\mealtime_records.json")
                    else:
                        dinner_time = "18:00"
                    if(event_json_writer(dinner_time,user_id,drugname)):
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='不好意思，您輸入了重複的資訊喔!\n或是您已輸入超過9筆的資訊'))   
                    else:
                        line_bot_api.reply_message(event.reply_token,TextSendMessage(text='好的，已幫您設定晚餐時段的提醒'))   
                else:
                    drugname = event.message.text
                    FlexMessage = json.load(open('function\\confirmation.json','r',encoding='utf-8'))
                    line_bot_api.push_message(user_id, FlexSendMessage(alt_text='remind',contents=FlexMessage))
    elif (event.message.type == "image"): #圖片下載方法取自:https://ithelp.ithome.com.tw/articles/10280087
        SendImage = line_bot_api.get_message_content(event.message.id)
        print(SendImage)
        #(同一個event token只能用一次@@)line_bot_api.reply_message(event.reply_token,TextSendMessage(text="已收到圖片，處理中..."))  
        path = 'function\\Picture' + event.message.id + '.jpg'
        with open(path, 'wb') as fd:
            for chenk in SendImage.iter_content():
                fd.write(chenk) 
        return_value = line_image_recognition(path)   
        print(return_value,":",type(return_value))
        line_bot_api.reply_message(event.reply_token,TextSendMessage(text=return_value))
        os.remove(path) #刪除用戶的圖片
def event_json_writer(time,id,drug_name):
    dictionary = {
    "time": time,
    "id": id,
    "drug_name": drug_name,
    }
    return event_jsonwriter.write(dictionary,"function\\medication_records.json")

def mealtime_json_writer(id,type,time):
    dictionary = {
    "id": id,
    "type": type,
    "time": time,
    }
    mealtime_jsonwriter.write(dictionary,"function\\mealtime_records.json")
def line_image_recognition(path):
    find = False
    recognition_result = text_recognition.recognize(path)
    return_value = ""
    for i in recognition_result:
        print(i)
        if(find==True):break
        return_value = medicine_check.fuzzy_search(i)
        if(return_value!=""):find = True
    if(find == False):
        return "對不起 Q_Q，沒有符合資料庫的結果!請自行查詢"
    else: 
        print(return_value)
        return return_value


def job():
    filename = "function\\medication_records.json"
    print(f'目前時間{datetime.now().strftime("%H:%M:%S")}，檢查檔案中...')
    if not os.path.isfile(filename):
        print("該檔案不存在!")
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
        data = json.loads(f)
        for i in data:
            if(i['time']==datetime.now().strftime("%H:%M")):
                userId = i['id']
                drug_name = i['drug_name']
                print('msg=提醒您吃%s的時間到了!&userId=%s'%(drug_name,userId))
                web = requests.get('https://2454-2402-7500-477-fb88-45fc-7c5d-fc55-7cba.ngrok-free.app/autosend?msg=提醒您吃%s的時間到了!&userId=%s'%(drug_name,userId))   
                if(web.status_code==200):print("傳送成功!") 
                 
if __name__ == "__main__":
    scheduler = BackgroundScheduler(timezone="Asia/Taipei")
    scheduler.add_job(job, 'interval', seconds=60) #每分鐘檢查一次
    scheduler.start()
    app.run()