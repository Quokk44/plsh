import pygame, time, os, sys, math, random

pygame.init()

spin=0

w=1600
h= w * (9/16)

screen = pygame.display.set_mode((w, h))

clock = pygame.time.Clock()
main = True
ingame = True

row=1

rate_data=[0,0,0,0]
keys = [0,0,0,0]
keyset = [0,0,0,0]

combo=0
combo_effect=0
combo_effect2=0
miss_anim=0
last_combo=0
maxframe = 60
fps = 0 
#초시계?
gst= time.time()
Time= time.time()-gst

mm=2
tst = Time +mm
t1=[]
t2=[]
t3=[]
t4=[]   

d_sound= pygame.mixer.Sound("kick.wav")
f_sound= pygame.mixer.Sound("snare.wav")
j_sound=pygame.mixer.Sound("hihat.wav")
k_sound=pygame.mixer.Sound("tom.wav")

combo_time=Time+1

Cpath=os.path.dirname(__file__)
Fpath=os.path.join('font')

rate="" #PERFECT 어쩌구 그거 바꾸는 변수임
ingame_font_rate = pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int(w/23))
rate_text= ingame_font_rate.render(str(rate), False, (255,255,255))

mode="edit"
max_combo=0
xkdlaj=None #타이머
p=60
selected_row = 0   
scroll_offset = 0

ty=h/100+8

#그니까 지금 일단 선택된 줄 하이라이트되는 거를 만들고 그 선택된 줄 별로 변수 그 변수로 y좌표 변수가 바뀌게 한 다음
#

speed=1#shxmthrehwhwjf

i1=False

a=0
aa=0

visible_rows=8

def rating(n): # 리듬게임 판정하는 거 리듬 게임 모드 이프문 밑에서 함수 키를 눌렀을 때 넣으면 됨
    global combo, miss_anim, last_combo, combo_effect, combo_effect2, combo_time, rate
    if abs(Time - rate_data[n - 1]) < 2 and abs(Time - rate_data[n - 1]) >= 1:
        last_combo = combo
        miss_anim = 1
        combo = 0 
        combo_effect = 0.2
        combo_time = Time + 1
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
        
        if mode == "edit":

            screen.fill((0,0,0))

            Time= time.time()-gst
            fps = clock.get_fps()

            if fps ==0:
                fps = maxframe

            
            

            
            #이거 배경인데 #해도 뭐가 달라지는지 모르게씀 
            pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, -int(w/100), w/4, h + int(w/50))) #배경?


            pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, - int(w/100), w/4, h+ int(w/50)), int(w/100)) #양쪽 세로선
    
            #pygame.draw.rect(screen, (255,255,255), (w / 2 , - int(w/100), w/4, h+ int(w/50)), int(w/600)) #양쪽 세로선



                                       #폰트 파일 경로                              얘는 글자 크기
            ingame_font_combo=pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF') , int((w/38) *combo_effect2)) #그래서 이변수 전체는 폰트 객체를 위미
            combo_text= ingame_font_combo.render(str(combo), False, (255,255,255))
                                #얘는 텍스트를 이미지로 변환 폰트.render(텍스트, 글자 테두리 부드럽게 할지 말지, 색상)
            rate_text= ingame_font_combo.render(str(rate), False, (255,255,255))
            rate_text= pygame.transform.scale(rate_text, (int(w/110*len(rate)*combo_effect2), int((w/58 * combo_effect *combo_effect2))))
                    #얘는 이미지 or 텍스트 원하는 크기 변환 pygamae.transform.scale(변환할 텍스트 or 이미지, (가로크기, 세로크기))
            ingame_font_miss=pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int((w/38) * miss_anim))
            miss_text= ingame_font_miss.render(str(last_combo), False, (255,0,0))


            for i in range(len(t1)):
                ty1=t1[i][0]
                if ty1 < (h / 12) * 9:
                    pygame.draw.rect(screen, (0,170,255), (w / 2 - w / 8, ty1, w / 16, h / 20))
            for i in range(len(t2)):
                ty2=t2[i][0]
                if ty2 < (h / 12) * 9:
                    pygame.draw.rect(screen, (80,255,120), (w / 2- w / 16, ty2, w / 16, h / 20))
            for i in range(len(t3)):
                ty3=t3[i][0]
                if ty3 < (h / 12) * 9:
                    pygame.draw.rect(screen, (255,225,0), (w / 2 , ty3, w / 16, h / 20))
            for i in range(len(t4)):
                ty4=t4[i][0]
                if ty4 < (h / 12) * 9:
                    pygame.draw.rect(screen, (255,0,180), (w / 2 + w / 16, ty4, w / 16, h / 20))


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                
                    ingame = False
                    main = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_rect.collidepoint(event.pos):  # 게임 시작 버튼 클릭 시
                        mode = "game"
                        gst = time.time()  # 이 줄 추가 - 타이머 리셋
                        i1 = False 
                    # 스피드 버튼 클릭 감지 추가
                    elif minus_rect.collidepoint(event.pos):
                        speed = max(0.1, speed - 0.1)
                    elif plus_rect.collidepoint(event.pos):
                        speed = min(3.0, speed + 0.1)
                    #pygame.quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        row+=1
                        for i in range(len(t1)):
                            t1[i][0]-=p
                        for i in range(len(t2)):
                            t2[i][0]-=p
                        for i in range(len(t3)):
                            t3[i][0]-=p
                        for i in range(len(t4)):
                            t4[i][0]-=p
                    if event.key == pygame.K_UP:  # ↑키로 위 행 선택
                        if row > 1:
                            row-=1
                            for i in range(len(t1)):
                                t1[i][0]+=p
                            for i in range(len(t2)):
                                t2[i][0]+=p
                            for i in range(len(t3)):
                                t3[i][0]+=p
                            for i in range(len(t4)):
                                t4[i][0]+=p
                    if event.key == pygame.K_d:
                        keyset[0] = 1
                        t1.append([ty, tst, row])
                        d_sound.play()  # 즉시 사운드 재생
                    if event.key == pygame.K_f:
                        keyset[1] = 1
                        t2.append([ty, tst, row])
                        f_sound.play()  # 즉시 사운드 재생
                    if event.key == pygame.K_j:
                        keyset[2] = 1
                        t3.append([ty, tst, row])
                        j_sound.play()  # 즉시 사운드 재생
                    if event.key == pygame.K_k:
                        keyset[3] = 1
                        t4.append([ty, tst, row])
                        k_sound.play()  # 즉시 사운드 재생
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_d:
                        keyset[0] = 0
                    if event.key == pygame.K_f:
                        keyset[1] = 0
                    if event.key == pygame.K_j:
                        keyset[2] = 0
                    if event.key == pygame.K_k:
                        keyset[3] = 0

            

            keys[0] += (keyset[0] - keys[0]) / (3*(maxframe / fps))
            keys[1] += (keyset[1] - keys[1]) / (3 * (maxframe / fps))
            keys[2] += (keyset[2] - keys[2]) / (3 * (maxframe / fps))
            keys[3] += (keyset[3] - keys[3]) / (3 * (maxframe / fps))
            
         
            #판정선?
            pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2)) #이거는 판정선 옆에 검정
            pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2), int(h/100)) #판정선

            # 선택된 줄 하이라이트
            highlight_rect = pygame.Rect(w / 2 - w / 8 -w/32,  h/100 , w / 4 + w/16, h / 20+h/60)
            pygame.draw.rect(screen, (255, 255, 255), highlight_rect, 6)
            

            pygame.draw.rect(screen, (255, 255, 255), (w / 2 - w / 15 -w / 27- w/100, (h / 24) * 19 + (h / 48) * keys[0], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), ((w / 2 -w / 27- w/100) - w/150, (h / 48) * 39 + (h / 48) * keys[1], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), (w / 2 +w/150, (h / 48) * 39 + (h / 48) * keys[2], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), (w / 2 + w /15, (h / 24) * 19 + (h / 48) * keys[3], w / 27 + w/100, h / 8 + h/70 ))


            rect1=pygame.Rect(w / 2 - w / 9+w/400, (h / 24) * 19 + (h / 48) * keys[0]+ h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (0, 170 - 100 * keys[0], 255 - 100 * keys[0]), rect1)
            rect2=pygame.Rect(w / 2 - w / 27 - w/150 - w/200, (h / 48) * 39 + (h / 48) * keys[1]+ h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (80- 60 * keys[1], 255 - 100 * keys[1], 120 - 100 * keys[1]), rect2)
            rect3=pygame.Rect(w / 2 + w/150 + w/200, (h / 48) * 39 + (h / 48) * keys[2] + h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (255 - 100 * keys[2], 225 - 100 * keys[2], 0), rect3)
            rect4=pygame.Rect(w / 2 + w / 15 + w/200, (h / 24) * 19 + (h / 48) * keys[3] + h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (255 - 100 * keys[3], 0 , 180 - 100 * keys[3]), rect4)

            miss_text.set_alpha(255-(255 / 4)* miss_anim)            
            
            _font = pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int(w/40))

            label = _font.render("D", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect1.center)
            screen.blit(label, label_rect)
            label = _font.render("F", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect2.center)
            screen.blit(label, label_rect)
            label = _font.render("J", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect3.center)
            screen.blit(label, label_rect)
            label = _font.render("K", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect4.center)
            screen.blit(label, label_rect)

            # 리듬게임 시작 버튼
            mouse_pos = pygame.mouse.get_pos()
            button_rect=pygame.Rect(w/2+w/6, h/2-h/4, w/5, h/12)
            pygame.draw.rect(screen, (255, 165, 0), button_rect, border_radius=4)
            btn_text = _font.render("Play Game", True, (0,0,0))
            btn_text_rect = btn_text.get_rect(center=button_rect.center)
            screen.blit(btn_text, btn_text_rect)

            _font = pygame.font.Font(None, int(w/40))

            button_rect1=pygame.Rect(w/18, h/2-h/4, w/5, h/12)
            button_rect2=pygame.Rect(w/18, h/2-h/8, w/5, h/12)
            button_rect3=pygame.Rect(w/18, h/2, w/5, h/12)
            button_rect4=pygame.Rect(w/18, h/2+h/8, w/5, h/12)
            pygame.draw.rect(screen, (0,170,255), button_rect1, border_radius=4)
            label = _font.render("kick : D", True, (0, 0, 0))
            label_rect = label.get_rect(center=button_rect1.center)
            screen.blit(label, label_rect)
            pygame.draw.rect(screen, (80,255,120), button_rect2, border_radius=4)
            label = _font.render("snare : F", True, (0, 0, 0))
            label_rect = label.get_rect(center=button_rect2.center)
            screen.blit(label, label_rect)
            pygame.draw.rect(screen, (255,225,0), button_rect3, border_radius=4)
            label = _font.render("hithat : J", True, (0, 0, 0))
            label_rect = label.get_rect(center=button_rect3.center)
            screen.blit(label, label_rect)
            pygame.draw.rect(screen, (255,0,180), button_rect4, border_radius=4)
            label = _font.render("tom : K", True, (0, 0, 0))
            label_rect = label.get_rect(center=button_rect4.center)
            screen.blit(label, label_rect)

            # 최고 콤보 표시 블록 추가
            if max_combo > 0:
                combo_rect = pygame.Rect(w/2+w/6, h/2-h/8, w/5, h/12)
                pygame.draw.rect(screen, (255, 215, 0), combo_rect, border_radius=4)
                combo_text = _font.render(f"Max Combo  {max_combo}", True, (0,0,0))
                combo_text_rect = combo_text.get_rect(center=combo_rect.center)
                screen.blit(combo_text, combo_text_rect)


               # 스피드드드
            speed_rect = pygame.Rect(w/18, h/2+h/4, w/5, h/12)
            pygame.draw.rect(screen, (200, 200, 200), speed_rect, border_radius=4)
            #-
            minus_rect = pygame.Rect(w/18 + w/80, h/2+h/4 + h/48, w/30, h/26)
            pygame.draw.rect(screen, (255, 100, 100), minus_rect, border_radius=3)
            minus_text = _font.render("-", True, (0, 0, 0))
            minus_text_rect = minus_text.get_rect(center=minus_rect.center)
            screen.blit(minus_text, minus_text_rect)
            #표시
            speed_text = _font.render(f"Speed: {speed:.1f}", True, (0, 0, 0))
            speed_text_rect = speed_text.get_rect(center=speed_rect.center)
            screen.blit(speed_text, speed_text_rect)
            #+
            plus_rect = pygame.Rect(w/18 + w/5 - w/20 +w/160, h/2+h/4 + h/48, w/30, h/26)
            pygame.draw.rect(screen, (100, 255, 100), plus_rect, border_radius=3)
            plus_text = _font.render("+", True, (0, 0, 0))
            plus_text_rect = plus_text.get_rect(center=plus_rect.center)
            screen.blit(plus_text, plus_text_rect)







        if mode == "game":

            screen.fill((0,0,0))
             
            Time= time.time()-gst
            fps = clock.get_fps()

            if fps ==0:
                fps = maxframe
            
            if not i1:
                i1 = True
                for i in range(len(t1)):
                    tst = Time + mm + t1[i][2] * (2/11)
                    t1[i][1] = tst
                    t1[i][0] = 0
                for i in range(len(t2)):
                    ty=0
                    #ty-=p*t2[i][2]
                    t2[i][0]=ty
                    tst= Time +mm + t2[i][2]*(2/11)
                    t2[i][1]=tst
                for i in range(len(t3)):
                    ty=0
                    #ty-=p*t3[i][2]
                    t3[i][0]=ty
                    tst= Time +mm + t3[i][2]*(2/11)
                    t3[i][1]=tst
                for i in range(len(t4)):
                    ty=0
                    #ty-=p*t4[i][2]
                    t4[i][0]=ty
                    tst= Time +mm + t4[i][2]*(2/11)
                    t4[i][1]=tst

            if len(t1)>0: #판정데이터 넣는거임 (tst를rate_data에 넣음)
                rate_data[0]=t1[0][1]
            if len(t2)>0:
                rate_data[1]=t2[0][1]
            if len(t3)>0:
                rate_data[2]=t3[0][1]
            if len(t4)>0:
                rate_data[3]=t4[0][1]  

            
            #이거 배경인데 #해도 뭐가 달라지는지 모르게씀 
            pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, -int(w/100), w/4, h + int(w/50))) #배경?


            pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, - int(w/100), w/4, h+ int(w/50)), int(w/100)) #양쪽 세로선
    
            #pygame.draw.rect(screen, (255,255,255), (w / 2 , - int(w/100), w/4, h+ int(w/50)), int(w/600)) #양쪽 세로선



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

            keys[0] += (keyset[0] - keys[0]) / (3*(maxframe / fps))
            keys[1] += (keyset[1] - keys[1]) / (3 * (maxframe / fps))
            keys[2] += (keyset[2] - keys[2]) / (3 * (maxframe / fps))
            keys[3] += (keyset[3] - keys[3]) / (3 * (maxframe / fps))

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

            
            # 여기에 추가 - 모든 노트가 끝났는지 체크
            if len(t1) == 0 and len(t2) == 0 and len(t3) == 0 and len(t4) == 0:
                if combo > max_combo:
                    max_combo = combo
                mode = "edit"
                combo = 0
                i1 = False

          #판정선?
            pygame.draw.rect(screen, (0,0,0), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2)) #이거는 판정선 옆에 검정
            pygame.draw.rect(screen, (255,255,255), (w / 2 - w / 8, (h / 12) * 9, w / 4, h / 2), int(h/100)) #판정선

            pygame.draw.rect(screen, (255, 255, 255), (w / 2 - w / 15 -w / 27- w/100, (h / 24) * 19 + (h / 48) * keys[0], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), ((w / 2 -w / 27- w/100) - w/150, (h / 48) * 39 + (h / 48) * keys[1], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), (w / 2 +w/150, (h / 48) * 39 + (h / 48) * keys[2], w / 27+ w/100, h / 8 + h/70 ))
            pygame.draw.rect(screen, (255, 255, 255), (w / 2 + w /15, (h / 24) * 19 + (h / 48) * keys[3], w / 27 + w/100, h / 8 + h/70 ))


            rect1=pygame.Rect(w / 2 - w / 9+w/400, (h / 24) * 19 + (h / 48) * keys[0]+ h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (0, 170 - 100 * keys[0], 255 - 100 * keys[0]), rect1)
            rect2=pygame.Rect(w / 2 - w / 27 - w/150 - w/200, (h / 48) * 39 + (h / 48) * keys[1]+ h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (80- 60 * keys[1], 255 - 100 * keys[1], 120 - 100 * keys[1]), rect2)
            rect3=pygame.Rect(w / 2 + w/150 + w/200, (h / 48) * 39 + (h / 48) * keys[2] + h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (255 - 100 * keys[2], 225 - 100 * keys[2], 0), rect3)
            rect4=pygame.Rect(w / 2 + w / 15 + w/200, (h / 24) * 19 + (h / 48) * keys[3] + h/140, w / 27, h / 8)
            pygame.draw.rect(screen, (255 - 100 * keys[3], 0 , 180 - 100 * keys[3]), rect4)

            miss_text.set_alpha(255-(255 / 4)* miss_anim)            
            
            _font = pygame.font.Font(os.path.join(Fpath, 'ARCADECLASSIC.TTF'), int(w/40))

            label = _font.render("D", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect1.center)
            screen.blit(label, label_rect)
            label = _font.render("F", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect2.center)
            screen.blit(label, label_rect)
            label = _font.render("J", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect3.center)
            screen.blit(label, label_rect)
            label = _font.render("K", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect4.center)
            screen.blit(label, label_rect)

             #여기 있는 애들이 위에서 만든 텍스트(이미지) 출력 .blit(출력할 텍스트, (x,y))
            screen.blit(combo_text, (w/2 - combo_text.get_width()/2, (h/12)*4 - combo_text.get_height()/2))
            screen.blit(rate_text, (w/2 - rate_text.get_width()/2, (h/12)*8-rate_text.get_height()/2))
            screen.blit(miss_text, (w/2 - miss_text.get_width()/2, (h/12)*4-miss_text.get_height()/2))







           
    
        pygame.display.flip()

        clock.tick(maxframe)



