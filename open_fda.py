from bs4 import BeautifulSoup 
import requests,json

def send_info(name):
    url = 'https://api.fda.gov/drug/label.json?search='
    drug_name = name
    response = requests.get(url+drug_name)
    info_output = ""
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html5lib')
        result = json.loads(soup.text)
        info_output = "藥名:\n%s\n適應症:\n"%drug_name
        info_output += (result['results'][0]['indications_and_usage'][0]) #適應症
        info_output += "\n藥品用量及外觀:\n"
        info_output += (result['results'][0]['dosage_and_administration'][0]) #藥品用量及外觀
        #輸出
        #f = open('123.txt', 'a') 
        #f.write(result['results'][0]['indications_and_usage'][0])
    else:
        info_output = "無法連接到OpenFDA,或是查不到該藥物!"
    if(len(info_output)>5000):
        info_output = info_output[:4997]+"..."
    return info_output


#if(__name__=="__main__"):  #for testing 1.Zoloft Tab 2.Depakine Tab 3.PONSTAN F.C.
#    print(send_info('PONSTAN F.C.')) 