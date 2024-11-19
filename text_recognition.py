import cv2,os,re,medicine_check
import pytesseract as pytess
from ckiptagger import data_utils, WS, POS, NER
from PIL import Image

def recognize(path):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE) #請改成自己的圖片
    img = Image.fromarray(img)
    img.save("function\\Picture\\tem.jpg",dpi=(30,30))
    img = cv2.imread("function\\Picture\\tem.jpg", cv2.IMREAD_GRAYSCALE)
    height, width = img.shape
    img = cv2.resize(img,(int(width*0.5),int(height*0.5)),interpolation=cv2.INTER_AREA)#請行調整比例，或參考https://vocus.cc/article/66f377acfd89780001e8a681
    img_gray = cv2.cvtColor(img,cv2.COLOR_RGB2BGR) #width*0.3,height*0.3
    result = pytess.image_to_string(img_gray, lang ='chi_tra',config="--psm 4") #假設文字大小可變

    #建立斷詞

    #第一次要下載模組，之後不用
    #data_utils.download_data_gdown("./")

    ws = WS("./data")
    pos = POS("./data")
    ner = NER("./data")

    regex_pattern = r'[^\u4e00-\u9fffA-Za-z0-9]' #藥名應該沒有數字吧?(0-9)
    result = re.sub(regex_pattern, '',result)
    sentence_list = [result]
    word_sentence_list = ws(
        sentence_list
    )

    pos_sentence_list = pos(word_sentence_list)

    entity_sentence_list = ner(word_sentence_list, pos_sentence_list)

    del ws
    del pos
    del ner

    words = []
    backword = word_sentence_list[0]

    #加入斷詞

    for word in backword:
            if(str.isascii(word)):
                words.append(word.strip()) #同java trim()
    print(words)
    #print(pytess.image_to_string(img_gray, lang ='chi_tra',config="--psm 4"))
    #cv2.imshow('Result', img_gray)
    #cv2.waitKey(0) #等待使用者關閉視窗
    os.remove("function\\Picture\\tem.jpg")
    return list(words)

#if(__name__=="__main__"):   #for testing
#    find = False
#    recognition_result = recognize("function\\Picture\\testpic6.jpg")
#    for i in recognition_result:
#        if(find==True):break
#        fuzzy_search_result = medicine_check.fuzzy_search(i)
#        for j in fuzzy_search_result:
#            if(j != "error"): 
#                print(j,":",fuzzy_search_result[j])
#                find = True
        