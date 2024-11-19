import json,fuzzywuzzy
from fuzzywuzzy import process

def fuzzy_search(search_name):
    with open("function\\medicine_info.json",'r',encoding='utf-8') as json_file:
        f =  json_file.read()
    data = json.loads(f)
    list = []

    for i in data:
        list.append(i['eng_drug_name'].upper())

    matche = "NOT_FOUND"
    matches = process.extract(search_name,list, limit=5, scorer=fuzzywuzzy.fuzz.token_sort_ratio)
    if(matches[0][1]>50):matche = matches[0][0] #要求字串至少要符合 50% 相似
    if(matche=="NOT_FOUND"):return ""
    else:
        output = ""
        for item in data:
            if item["eng_drug_name"] == matches[0][0]:
                output = "英文藥名:%s\n中文藥名:%s\n適應症:%s\n使用方法:%s\n其他資訊:%s"%(item["eng_drug_name"],item["zh_drug_name"],item["indications"],item["usage"],item["other_info"])
                return output
        #return next(item for item in data if item["eng_drug_name"] == matches[0][0])

#if __name__ == "__main__": #for_testing
#    result = fuzzy_search("Depakine") 
#    print(result)