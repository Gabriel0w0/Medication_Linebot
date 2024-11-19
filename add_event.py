from linebot.models import CarouselColumn,PostbackAction
import json,os
def add(user_id,filename):
    events = []
    if not os.path.isfile(filename):
        return events
    else:
        with open(filename,'r',encoding='utf-8') as json_file:
            f =  json_file.read()
            data = json.loads(f)
        if(type(data)==type(events)):
            print(data)
            for i in data:
                if(i['id']==user_id):
                    events.append(CarouselColumn(
                        title=i['drug_name'],
                        text=i['time'],
                        actions=[
                        PostbackAction(
                        label='刪除',
                        data = "%s"%(i['no.'])
                        )
                ]
            ))           
        return events
        
#if(__name__=="__main__"): for_testing
#    print(add("","function\\medication_records.json"))