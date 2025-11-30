import pygame, math, time, os, random

pygame.init()

w=1600
h= w * (9/16)

screen = pygame.display.set_mode((w, h))

spin = 0

clock = pygame.time.Clock()

main = True
ingame = True

rate_data=[0,0,0,0] #노트 판정시간 저장? 
#그니까 이 판정시간이라는 건 노트가 판정선에 도착하는 시간임
keys = [0,0,0,0] #키 애니메이션 조절해줌 0->1까지 서서히 변함
keyset = [0,0,0,0] #아 키 눌렸을 떄 아릴때 0/1

combo=0
combo_effect=0
combo_effect2=0
miss_anim=0
last_combo=0
maxframe = 60
fps = 0
#초시계?
gst= time.time()
Time= time.time()-gst #프로그램이 시작하고 얼마나 지났는지 초
ty=0#노트의 y좌표?
tst = Time
t1=[] #각 노트별 y좌표, ㅠㅏㄴ정시간
t2=[]
t3=[]
t4=[]   

combo_time=Time+1 #1초 동안 있음 콤보가

Cpath=os.path.dirname(__file__)
Fpath=os.path.join('font')

rate=""
ingame_font_rate = pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int(w/23))
rate_text= ingame_font_rate.render(str(rate), False, (255,255,255))

def sum_note(n): #노트 생성하는 함수
    ty=0#노트의 y좌표?
    tst = Time +5 #노트 소환 시간 +5 == 노트 판정 시간
    #노트가 키를 누른 시점 기준 5초 뒤에 판정선에 닿는당
    if n ==1:
        t1.append([ty, tst]) #ty은 y좌표, tst는 판정 시간
    if n ==2: 
        t2.append([ty, tst])
    if n ==3:
        t3.append([ty, tst])
    if n ==4:
        t4.append([ty, tst])

speed=1#shxmthrehwhwjf

notesumt=0 #노트 자동생성변수?

a=0
aa=0



def rating(n):
    global combo, miss_anim, last_combo, combo_effect, combo_effect2, combo_time, rate
    if abs(Time - rate_data[n - 1]) < 2 and abs(Time - rate_data[n - 1]) >= 1:
        last_combo = combo
        miss_anim = 1
        combo = 0 
        combo_effect = 0.2
        combo_time = Time+1
        combo_effect2 = 1.3
        rate = "WORST"
    if abs(Time - rate_data[n - 1]) < 1 and abs(Time - rate_data[n - 1]) >= 0.35:
        last_combo = combo
        miss_anim = 1
        combo = 0 
        combo_effect = 0.2
        combo_time = Time + 1
        combo_effect2 = 1.3
        rate = "BAD"
    if abs(Time - rate_data[n - 1]) < 0.35 and abs(Time - rate_data[n - 1]) >= 0.07:
        combo_effect = 0.2
        combo_time = Time + 1
        combo_effect2 = 1.3
        rate = "GOOD"
        combo += 1
    if abs(Time - rate_data[n - 1]) < 0.07 and abs(Time - rate_data[n - 1]) >= 0.035:
        combo_effect = 0.2
        combo_time = Time + 1
        combo_effect2 = 1.3
        rate = "GREAT"
        combo += 1
    if abs(Time - rate_data[n - 1]) < 0.035 and abs(Time - rate_data[n - 1]) >= 0:
        combo_effect = 0.2
        combo_time = Time + 1
        combo_effect2 = 1.3
        rate = "PERFECT"
        combo += 1



while main:
    while ingame:

        if len(t1)>0: #판정데이터 넣는거임 (tst를rate_data에 넣음)
            rate_data[0]=t1[0][1]
        if len(t2)>0:
            rate_data[1]=t2[0][1]
        if len(t3)>0:
            rate_data[2]=t3[0][1]
        if len(t4)>0:
            rate_data[3]=t4[0][1]

        if Time > 0.2*notesumt: #이거 자동으로 노트 생성(안가져감)
            notesumt+=1
            while a==aa:
                a=random.randint(1,4)
            sum_note(a)
            aa=a
            
        Time= time.time()-gst
        fps = clock.get_fps()
                                            #폰트 파일 경로                              얘는 글자 크기
        ingame_font_combo=pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF') , int((w/38) *combo_effect2)) #그래서 이변수 전체는 폰트 객체를 위미
        combo_text= ingame_font_combo.render(str(combo), False, (255,255,255))
                                #얘는 텍스트를 이미지로 변환 폰트.render(텍스트, 글자 테두리 부드럽게 할지 말지, 색상)
        rate_text= ingame_font_combo.render(str(rate), False, (255,255,255))
        rate_text= pygame.transform.scale(rate_text, (int(w/110*len(rate)*combo_effect2), int((w/58 * combo_effect *combo_effect2))))
                    #얘는 이미지 or 텍스트 원하는 크기 변환 pygamae.transform.scale(변환할 텍스트 or 이미지, (가로크기, 세로크기))
        ingame_font_miss=pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int((w/38) * miss_anim))
        miss_text= ingame_font_miss.render(str(last_combo), False, (255,0,0))



        if fps ==0:
            fps = maxframe


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                
                ingame = False
                main = False
                
                #pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d:
                    keyset[0] = 1
                    if len(t1)>0:
                        if t1[0][0]> h/3 : #노트가 화면 위 기준 3분의1지점부터판정시ㄱ덕
                            rating(1) #키가 눌려진 시점의 초-노트 판정 시간 이 그래서 perpecct 어쩌구 뜸
                            del t1[0] #판정된거 지워주기
                if event.key == pygame.K_f:
                    keyset[1] = 1
                    if len(t2)>0:
                        if t2[0][0]> h/3:
                            rating(2)
                            del t2[0]
                if event.key == pygame.K_j:
                    keyset[2] = 1
                    if len(t3)>0:
                        if t3[0][0]> h/3:
                            rating(3)
                            del t3[0]
                if event.key == pygame.K_k:
                    keyset[3] = 1
                    if len(t4)>0:
                        if t4[0][0]> h/3:
                            rating(4)
                            del t4[0]
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_d:
                    keyset[0] = 0
                if event.key == pygame.K_f:
                    keyset[1] = 0
                if event.key == pygame.K_j:
                    keyset[2] = 0
                if event.key == pygame.K_k:
                    keyset[3] = 0


        screen.fill((0,0,0))

        keys[0] += (keyset[0] - keys[0]) / (3*(maxframe / fps))
        keys[1] += (keyset[1] - keys[1]) / (3 * (maxframe / fps))
        keys[2] += (keyset[2] - keys[2]) / (3 * (maxframe / fps))
        keys[3] += (keyset[3] - keys[3]) / (3 * (maxframe / fps))
        #이거 부드럽게 키 움직이느는거임
        #텍스트의 움직임들을 정해주는코드 그니까 텍스트 애니메이션
        #얘도 콤보 글자랑 판정 글자랑 miss 글자 부드럽게 애니메이션 넣어주는 거임
        if Time>combo_time:
            combo_effect += (0-combo_effect) / (7* (maxframe / fps))
        if Time<combo_time:
            combo_effect += (1 - combo_effect) / (7* (maxframe / fps))

        combo_effect2+= (2 - combo_effect2) / (7* (maxframe / fps))

        miss_anim += (4 - miss_anim) / (14* (maxframe / fps))

        #이거 배경인데 #해도 뭐가 달라지는지 모르게씀 
        pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, -int(w/100), w/4, h + int(w/50))) #배경?


        #키보드 누르면 리듬게임 이펙트 나옴 ㅎㅎ
        for i in range(7):
            i+=1
            # pygame.draw.rect(표시할 화면, 색상어라ㅓ어,                                           (x,                             y,                              가로,           세로))
            pygame.draw.rect(screen, (200-((200/7)*i),200-((200/7)*i), 200-((200/7)*i)), (w/2-w/8+w/32-(w/32)* keys[0], (h / 12)* 9 - (h/30)*keys[0]*i, w /16 *keys[0], (h/35)/i))
        for i in range(7):
            i+=1
            pygame.draw.rect(screen, (200-((200/7)*i),200-((200/7)*i), 200-((200/7)*i)), (w/2- w/16 +w/32-(w/32)* keys[1], (h / 12)* 9 - (h/30)*keys[1]*i, w /16 *keys[1], (h/35)/i))
        for i in range(7):
            i+=1
            pygame.draw.rect(screen, (200-((200/7)*i),200-((200/7)*i), 200-((200/7)*i)), (w/2+ w/32-(w/32)* keys[2], (h / 12)* 9 - (h/30)*keys[2]*i, w /16 *keys[2], (h / 35) / i))
        for i in range(7):
            i+=1
            pygame.draw.rect(screen, (200-((200/7)*i),200-((200/7)*i), 200-((200/7)*i)), (w/2+w/16+w/32-(w/32)* keys[3], (h / 12)* 9 - (h/30)*keys[3]*i, w /16 *keys[3], (h/35)/i))
        
        pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, - int(w/100), w/4, h+ int(w/50)), int(w/100)) #양쪽 세로선
        

        #note hh
        #노트의 핵심
        #렉이 걸려도 노트를 일정 속도로 내려오게 함4
        for tile_date in t1:
            tile_date[0] = (h/12) *9 + (Time - tile_date[1]) *350* speed * (h / 900)
            #판정선 위치 기준(h/12)*9
            #현재시간(time)-노트 소환시간(tlie_date[1])*350 위치로 이동?
            #시간 경과 --> 차 증가 --> 파이게임 좌표 시스템으로 노트 내려감
            #계산 기준 == 판정선 --> 노트 소환 시간 +2
            #그러면 time - tile_date[1] 부분이 -로 시작 --> 추가해준 2초 동안 내려옴
            pygame.draw.rect(screen, (0,170,255), (w / 2 - w / 8, tile_date[0] - h/100, w / 16, h / 20))
            if tile_date[0] > h-(h/9):
                last_combo = combo #여기부터
                miss_anim=1
                combo =0
                combo_effect = 0.2
                combo_time = Time + 1
                combo_effect2 = 1.3
                rate = "MISS" #여기까지 MISS 판정
                t1.remove(tile_date) #노트 놓치면 사라지는 거
        for tile_date in t2:
            tile_date[0] = (h/12) *9 + (Time - tile_date[1]) *350* speed * (h / 900)
            pygame.draw.rect(screen, (80,255,120), (w / 2 - w / 16, tile_date[0] - h/100, w / 16, h / 20))
            if tile_date[0] > h-(h/9):
                last_combo = combo #여기부터
                miss_anim=1
                combo =0
                combo_effect = 0.2
                combo_time = Time + 1
                combo_effect2 = 1.3
                rate = "MISS" #여기까지 MISS 판정
                t2.remove(tile_date)
        for tile_date in t3:
            tile_date[0] = (h/12) *9 + (Time - tile_date[1]) *350* speed * (h / 900)
            pygame.draw.rect(screen, (255,225,0), (w / 2 , tile_date[0] - h/100, w / 16, h / 20))
            if tile_date[0] > h-(h/9):
                last_combo = combo #여기부터
                miss_anim=1
                combo =0
                combo_effect = 0.2
                combo_time = Time + 1
                combo_effect2 = 1.3
                rate = "MISS" #여기까지 MISS 판정
                t3.remove(tile_date)
        for tile_date in t4:
            tile_date[0] = (h/12) *9 + (Time - tile_date[1]) *350* speed * (h / 900)
            pygame.draw.rect(screen, (255,0,180), (w / 2 + w / 16, tile_date[0] - h/100, w / 16, h / 20))
            if tile_date[0] > h-(h/9):
                last_combo = combo #여기부터
                miss_anim=1
                combo =0
                combo_effect = 0.2
                combo_time = Time + 1
                combo_effect2 = 1.3
                rate = "MISS" #여기까지 MISS 판정 
                t4.remove(tile_date)

        
        #판정선?
        pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2))
        pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2), int(h/100)) #판정선

        #리듬게임 밑에 누르는 부분 디자인

        pygame.draw.rect(screen, (255 - 100 * keys[0],255 - 100 * keys[0], 255 - 100 * keys[0]), (w / 2 - w / 9, (h / 24) * 19 + (h / 48) * keys[0], w / 27, h / 8), int(h / 150))
        pygame.draw.rect(screen, (255 - 100 * keys[3],255 - 100 * keys[3], 255 - 100 * keys[3]), (w / 2 + w / 13.5, (h / 24) * 19 + (h / 48) * keys[3], w / 27, h / 8), int(h / 150))

        pygame.draw.circle(screen, (150, 150, 150), (w / 2, (h / 24) * 21), (w / 20), int(h / 200))
        pygame.draw.line(screen, (150, 150, 150), (w / 2 - math.sin(spin) * 25 * (w / 1600), (h / 24) * 21 - math.cos(spin) * 25 * (w / 1600)), (w / 2 + math.sin(spin) * 25 * (w / 1600), (h / 24) * 21 + math.cos(spin) * 25 * (w / 1600)), int(w / 400))
        spin += (speed / 20 * (maxframe / fps))


        pygame.draw.rect(screen, (255 - 100 * keys[1], 255 - 100 * keys[1], 255 - 100 * keys[1]), (w / 2 - w / 18, (h / 48) * 39 + (h / 48) * keys[1], w / 27, h / 8))
        pygame.draw.rect(screen, (0,0, 0), (w / 2 - w / 18, (h / 48) * 43 + (h / 48) * (keys[1] * 1.2), w / 27, h / 64), int(h / 150))
        pygame.draw.rect(screen, (50,50, 50), (w / 2 - w / 18, (h / 48) * 39 + (h / 48) * keys[1], w / 27, h / 8), int(h / 150))

        pygame.draw.rect(screen, (255 - 100 * keys[2], 255 - 100 * keys[2], 255 - 100 * keys[2]), (w / 2 + w / 58, (h / 48) * 39 + (h / 48) * keys[2], w / 27, h / 8))
        pygame.draw.rect(screen, (0,0, 0), (w / 2 + w / 58, (h / 48) * 43 + (h / 48) * (keys[2] * 1.2), w / 27, h / 64), int(h / 150))
        pygame.draw.rect(screen, (50,50, 50), (w / 2 + w / 58, (h / 48) * 39 + (h / 48) * keys[2], w / 27, h / 8), int(h / 150))

        miss_text.set_alpha(255-(255 / 4)* miss_anim)
        
        #여기 있는 애들이 위에서 만든 텍스트(이미지) 출력 .blit(출력할 텍스트, (x,y))
        screen.blit(combo_text, (w/2 - combo_text.get_width()/2, (h/12)*4 - combo_text.get_height()/2))
        screen.blit(rate_text, (w/2 - rate_text.get_width()/2, (h/12)*8-rate_text.get_height()/2))
        screen.blit(miss_text, (w/2 - miss_text.get_width()/2, (h/12)*4-miss_text.get_height()/2))

        pygame.display.flip()
 
        clock.tick(maxframe)

   