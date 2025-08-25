import random
from collections import Counter
import urllib.request
import json

# 0. 한국어 불용어 사전을 txt 파일로 만드는 함수
def making_ko_stopwords_txt():
    else_meaning_words = ['와우','이처럼','증','머','뭉치','마주','치기','대하','잔','오지','면','누','졸리','자고','접','별개','작','화','시스','던바','조','음','비롯','거르','니','사람과','두','대신','움', '함','난','랄','타','로미','부','뱅','이해해','졸라','증','머','존','기','하라','레이티','미처','잔','누우','고','크게','유','온','쉬','휘','번의','둘리','삼고']
    words = ['미가','어주','대로','이시','속이','마인','주신','주세', '보세','아함','관해','너와','시인이자','자기계','아들러','이젠','뜻밖','이때','인지의','이세', '가에','지게','다다','소산','언서이자','라비','이르렀고','문하','있으며','가정과','잠자는','섹시해지','감과','빠숑','하려','데르스','일하','택트','하나둘','보사','테러와의','세가지','드맵']
    counting_words = ['번','권','세','개','마리','켤레','줄','몰','미터','킬로그램','킬로','리터','달러','헤르츠','파스칼','바이트','보루','다스','매','장','개월','일','분','명','원']
    josa_words = ['이나','처럼','이자','이기','마다','이면']
    depending_words = ['듯','뿐','게','식','때문','셈','때로는','데','쯤']
    adverb = ['그때그때',"꽤",'푹','미처','아주','매년','단','이제','틈틈이','주로','매우','고루','중','이후','막상','도대체','별로','진짜','저절로','번번이']
    adjective_words = ['모든','최대한','내']
    verb_words = ['알다','풀다','지다']
    stopwords = ['은','는','이','가','을','를','가','와','들','다','도','부터','까지','에','나','너','그','걔','얘','마따나','이다','이야말로','대한',
                '통해','수록','더','위해','위한','대하여','관한','관해','이다','롭다','다','에서는','에서의','임','거나']
    ko_stopwords = "아 휴 아이구 아이쿠 아이고 어 나 우리 저희 따라 의해 을 를 에 의 가 으로 로 에게 뿐이다 의거하여 근거하여 입각하여 기준으로 예하면 예를 들면 예를 들자면 저 소인 소생 저희 지말고 하지마 하지마라 다른 물론 또한 그리고 비길수 없다 해서는 안된다 뿐만 아니라 만이 아니다 만은 아니다 막론하고 관계없이 그치지 않다 그러나 그런데 하지만 든간에 논하지 않다 따지지 않다 설사 비록 더라도 아니면 만 못하다 하는 편이 낫다 불문하고 향하여 향해서 향하다 쪽으로 틈타 이용하여 타다 오르다 제외하고 이 외에 이 밖에 하여야 비로소 한다면 몰라도 외에도 이곳 여기 부터 기점으로 따라서 할 생각이다 하려고하다 이리하여 그리하여 그렇게 함으로써 하지만 일때 할때 앞에서 중에서 보는데서 으로써 로써 까지 해야한다 일것이다 반드시 할줄알다 할수있다 할수있어 임에 틀림없다 한다면 등 등등 제 겨우 단지 다만 할뿐 딩동 댕그 대해서 대하여 대하면 훨씬 얼마나 얼마만큼 얼마큼 남짓 여 얼마간 약간 다소 좀 조금 다수 몇 얼마 지만 하물며 또한 그러나 그렇지만 하지만 이외에도 대해 말하자면 뿐이다 다음에 반대로 반대로 말하자면 이와 반대로 바꾸어서 말하면 바꾸어서 한다면 만약 그렇지않으면 까악 툭 딱 삐걱거리다 보드득 비걱거리다 꽈당 응당 해야한다 에 가서 각 각각 여러분 각종 각자 제각기 하도록하다 와 과 그러므로 그래서 고로 한 까닭에 하기 때문에 거니와 이지만 대하여 관하여 관한 과연 실로 아니나다를가 생각한대로 진짜로 한적이있다 하곤하였다 하 하하 허허 아하 거바 와 오 왜 어째서 무엇때문에 어찌 하겠는가 무슨 어디 어느곳 더군다나 하물며 더욱이는 어느때 언제 야 이봐 어이 여보시오 흐흐 흥 휴 헉헉 헐떡헐떡 영차 여차 어기여차 끙끙 아야 앗 아야 콸콸 졸졸 좍좍 뚝뚝 주룩주룩 솨 우르르 그래도 또 그리고 바꾸어말하면 바꾸어말하자면 혹은 혹시 답다 및 그에 따르는 때가 되어 즉 지든지 설령 가령 하더라도 할지라도 일지라도 지든지 몇 거의 하마터면 인젠 이젠 된바에야 된이상 만큼	어찌됏든 그위에 게다가 점에서 보아 비추어 보아 고려하면 하게될것이다 일것이다 비교적 좀 보다더 비하면 시키다 하게하다 할만하다 의해서 연이서 이어서 잇따라 뒤따라 뒤이어 결국 의지하여 기대여 통하여 자마자 더욱더 불구하고 얼마든지 마음대로 주저하지 않고 곧 즉시 바로 당장 하자마자 밖에 안된다 하면된다 그래 그렇지 요컨대 다시 말하자면 바꿔 말하면 즉 구체적으로 말하자면 시작하여 시초에 이상 허 헉 허걱 바와같이 해도좋다 해도된다 게다가 더구나 하물며 와르르 팍 퍽 펄렁 동안 이래 하고있었다 이었다 에서 로부터 까지 예하면 했어요 해요 함께 같이 더불어 마저 마저도 양자 모두 습니다 가까스로 하려고하다 즈음하여 다른 다른 방면으로 해봐요 습니까 했어요 말할것도 없고 무릎쓰고 개의치않고 하는것만 못하다 하는것이 낫다 매 매번 들 모 어느것 어느 로써 갖고말하자면 어디 어느쪽 어느것 어느해 어느 년도 라 해도 언젠가 어떤것 어느것 저기 저쪽 저것 그때 그럼 그러면 요만한걸 그래 그때 저것만큼 그저 이르기까지 할 줄 안다 할 힘이 있다 너 너희 당신 어찌 설마 차라리 할지언정 할지라도 할망정 할지언정 구토하다 게우다 토하다 메쓰겁다 옆사람 퉤 쳇 의거하여 근거하여 의해 따라 힘입어 그 다음 버금 두번째로 기타 첫번째로 나머지는 그중에서 견지에서 형식으로 쓰여 입장에서 위해서 단지 의해되다 하도록시키다 뿐만아니라 반대로 전후 전자 앞의것 잠시 잠깐 하면서 그렇지만 다음에 그러한즉 그런즉 남들 아무거나 어찌하든지 같다 비슷하다 예컨대 이럴정도로 어떻게 만약 만일 위에서 서술한바와같이 인 듯하다 하지 않는다면 만약에 무엇 무슨 어느 어떤 아래윗 조차 한데 그럼에도 불구하고 여전히 심지어 까지도 조차도 하지 않도록 않기 위하여 때 시각 무렵 시간 동안 어때 어떠한 하여금 네 예 우선 누구 누가 알겠는가 아무도 줄은모른다 줄은 몰랏다 하는 김에 겸사겸사 하는바 그런 까닭에 한 이유는 그러니 그러니까 때문에 그 너희 그들 너희들 타인 것 것들 너 위하여 공동으로 동시에 하기 위하여 어찌하여 무엇때문에 붕붕 윙윙 나 우리 엉엉 휘익 윙윙 오호 아하 어쨋든 만 못하다	하기보다는 차라리 하는 편이 낫다 흐흐 놀라다 상대적으로 말하자면 마치 아니라면 쉿 그렇지 않으면 그렇지 않다면 안 그러면 아니었다면 하든지 아니면 이라면 좋아 알았어 하는것도 그만이다 어쩔수 없다 하나 일 일반적으로 일단 한켠으로는 오자마자 이렇게되면 이와같다면 전부 한마디 한항목 근거로 하기에 아울러 하지 않도록 않기 위해서 이르기까지 이 되다 로 인하여 까닭으로 이유만으로 이로 인하여 그래서 이 때문에 그러므로 그런 까닭에 알 수 있다 결론을 낼 수 있다 으로 인하여 있다 어떤것 관계가 있다 관련이 있다 연관되다 어떤것들 에 대해 이리하여 그리하여 여부 하기보다는 하느니 하면 할수록 운운 이러이러하다 하구나 하도다 다시말하면 다음으로 에 있다 에 달려 있다 우리 우리들 오히려 하기는한데 어떻게 어떻해 어찌됏어 어때 어째서 본대로 자 이 이쪽 여기 이것 이번 이렇게말하자면 이런 이러한 이와 같은 요만큼 요만한 것 얼마 안 되는 것 이만큼 이 정도의 이렇게 많은 것 이와 같다 이때 이렇구나 것과 같이 끼익 삐걱 따위 와 같은 사람들 부류의 사람들 왜냐하면 중의하나 오직 오로지 에 한하다 하기만 하면 도착하다 까지 미치다 도달하다 정도에 이르다 할 지경이다 결과에 이르다 관해서는 여러분 하고 있다 한 후 혼자 자기 자기집 자신 우에 종합한것과같이 총적으로 보면 총적으로 말하면 총적으로 대로 하다 으로서 참 그만이다 할 따름이다 쿵 탕탕 쾅쾅 둥둥 봐 봐라 아이야 아니 와아 응 아이 참나 년 월 일 령 영 일 이 삼 사 오 육 륙 칠 팔 구 이천육 이천칠 이천팔 이천구 하나 둘 셋 넷 다섯 여섯 일곱 여덟 아홉 령 영 그리고"
    ko_stopwords = ko_stopwords.split()

    stopwords_list = []

    for list in [else_meaning_words, counting_words, josa_words, depending_words, adverb, adjective_words, verb_words, stopwords, ko_stopwords, words]:
        stopwords_list.extend(list)

    stopwords_list = set(stopwords_list)
    len(stopwords_list)

    # import pandas as pd
    # pd.DataFrame(stopwords_list)

    with open('korean_stopwords.txt', 'w', encoding='utf-8') as f:
        for i in stopwords_list:
            f.write(i + '\n')


# 1. 데이터셋 만드는 함수 
# 네이버 책 api 에서 책 description 긁어오기

def getting_dataset(id, secret):
    client_id = id
    client_secret = secret

    description_raw_data = []
    text_list = ['뇌','건강','패션','인공지능','관계','심리','여행','투자','마음','정치','사랑','철학','기술','음악','가구','건축','절약','감정','자존감','운동']


    for text in text_list:
        encText = urllib.parse.quote(text)

        try:
            for num in range(1,1000,100):
                url='https://openapi.naver.com/v1/search/book.json?query='+encText+f"&display=100&start={num}"

                request = urllib.request.Request(url)

                request.add_header('X-Naver-client-id',client_id)
                request.add_header('X-Naver-Client-secret',client_secret)

                response = urllib.request.urlopen(request)

                response_body=response.read().decode('utf-8')
                response_data = json.loads(response_body)
                response_items = response_data['items']

                for items in response_items:
                    description_raw_data.append(items['description'])
        except:
            continue
    return description_raw_data


# 2. 불용어 txt 파일 로드하는 함수
def load_stopwords(filepath):
    with open(filepath, 'r',encoding='utf-8') as f:
        stopwords = [line.strip() for line in f]
    return stopwords


# 3. 빈도 기반 사전 만드는 함수 
def making_vocab_dict(preprocessed_sentences):
    vocab_dict={}

    for sentence in preprocessed_sentences:
        word_counts = Counter(sentence)
        for word, cnt in word_counts.items():
            if word not in vocab_dict:
                vocab_dict[word] =1
            else:
                vocab_dict[word]+=1
    return vocab_dict


# 4. 단어 사전에서 출현 빈도 freq 이하인 것들 제거하고 반환하는 함수
def remove_low_freq_in_dict(vocab_dict,freq):
    new_dict={}
    for key, cnt in vocab_dict.items():
        if cnt<=freq:
            continue
        else:
            new_dict[key] = cnt
    return new_dict

# 5. 랜덤으로 A와 B를 만드는 함수
def make_A_and_B(key_list, model):
    while True:
        A = key_list[random.randint(0,len(key_list)-1)]
        print(A)

        sim_list = model.wv.most_similar(A, topn=2000)
        A_list = []

        for word, percentage in sim_list:
            if percentage>= 0.8:
                A_list.append([word,percentage])
            else:
                break
        
        if len(A_list)!=0:
            break

    B = A_list[random.randint(0,len(A_list)-1)][0]

    return A, B, A_list



# 6. game에 쓰일 ABC 만드는 함수
def prepare_for_ABC(vocab_dict, model):
    key_list = [key for key in vocab_dict.keys()]

    while True:
    # 랜덤으로 A를 뽑는다
        A, B, A_list = make_A_and_B(key_list, model)

        # B와 C가 같은지 확인
        # 다르면 C 그대로 유지
        num = 0
        while True:
            # 만약 num 이 sim_list 길이와 같아지면 A, B를 다시 뽑도록 함. 
            if num == len(A_list):
                A, B, A_list = make_A_and_B(vocab_dict, model)
                num = 0
                continue
            C = A_list[random.randint(0,len(A_list)-1)][0]
            if B == C or A == C :
                num += 1
                continue
            else:
                break

        # C와 유사도 높은 것들 중에 하나 골라 정답으로 처리
        while True:
            answer_list =[]
            answer_dict = {word:percentage for word, percentage in model.wv.most_similar(C)}
            for word, percentage in answer_dict.items():
                if percentage < 0.8:
                    break
                else:
                    answer_list.append([word, percentage])
            if len(answer_list) != 0:
                break

        answer = answer_list[random.randint(0,len(answer_list)-1)][0]
        break

    return A, B, C, answer




# 게임 플레이하는 함수
def play_game(opportunity, vocab_dict, model):
    A, B, C, answer = prepare_for_ABC(vocab_dict, model)

    print(f'관계 [{A} : {B} = {C} : ? ]')

    sim=0
    count =0

    while count<opportunity:
        D = input(f'관계 [{A} : {B} = {C} : ? ]')
        sim = model.wv.similarity(C,D)
        print(f'당신의 답변 "{D}"과 모델 예측의 유사도: {sim}')
    
        if sim <0.5:
            print('아쉽네요. 더 생각해보세요.')
            print()
        else:
            break
        count+=1

    print(f'모델이 예측한 가장 적합한 단어: {answer}')
    print('정답입니다~')
    print()


# txt 파일로 저장하는 파일
def making_txt_file (file_name, data):
    with open(file_name, 'w', encoding='utf-8') as f:
            for i in data:
                f.write(i + '\n')


