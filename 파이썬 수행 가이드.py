import pygame  # pygame 라이브러리 임포트 (게임 제작용)
import sys      # 시스템 종료 등을 위한 sys 모듈
import time     # 시간 지연 및 타이머 제어를 위한 time 모듈

# --- pygame 초기화 ---
pygame.init()

# --- 화면 설정 ---
screen = pygame.display.set_mode((1100, 830))  # 게임 창 크기 설정 (가로 1100, 세로 830)
pygame.display.set_caption("🎵 Rhythm Maker Infinite Grid + Game Mode + Final Score Screen")  # 창 제목 설정
font = pygame.font.Font(None, 32)  # 기본 폰트 설정 (크기 32)
clock = pygame.time.Clock()  # FPS 제어용 Clock 객체 생성

# --- 색상 정의 (RGB 형식) ---
BG = (20, 20, 25)             # 배경색
WHITE = (240, 240, 240)       # 흰색
LINE = (70, 70, 90)           # 그리드 선 색
HIGHLIGHT = (100, 180, 255)   # 선택된 줄 하이라이트 색
BUTTON = (80, 200, 120)       # 버튼 색상 (기본)
BUTTON_HOVER = (70, 180, 110) # 버튼 색상 (마우스 오버 시)
SPEED_BTN = (100, 100, 120)   # 속도 조절 버튼 색
GREEN = (50, 205, 50)         # Perfect 텍스트 색
YELLOW = (255, 215, 0)        # Good 텍스트 색
RED = (255, 69, 58)           # Miss 텍스트 색

# --- 각 트랙별 색상 (Q, W, E, R, T 키) ---
TRACK_COLORS = {
    "Q": (255, 99, 71),    # 킥 드럼 (빨강)
    "W": (255, 165, 0),    # 스네어 (주황)
    "E": (255, 255, 0),    # 하이햇 (노랑)
    "R": (0, 191, 255),    # 베이스 (하늘색)
    "T": (144, 238, 144)   # 탐탐 (연두색)
}

# --- 트랙 관련 변수 ---
keys = list(TRACK_COLORS.keys())  # 사용할 키 목록 [Q, W, E, R, T]
num_cols = len(keys)               # 열(트랙) 개수

# --- 그리드 및 UI 위치/크기 설정 ---
tile_size = 60         # 하나의 그리드 셀 크기
visible_rows = 8      # 한 번에 보이는 행의 수
grid_x, grid_y = 150, 120  # 그리드 시작 좌표

# --- 데이터 구조 ---
blocks = []            # 사용자가 입력한 블록 데이터 (col, row, color)
selected_row = 0       # 현재 선택된 행 번호
scroll_offset = 0      # 화면 스크롤 오프셋 (위아래 이동용)

# --- UI 버튼 설정 ---
button_rect = pygame.Rect(400, 740, 220, 55)  # 리듬게임 시작 버튼 위치 및 크기
minus_rect = pygame.Rect(660, 740, 45, 55)    # 속도 - 버튼
plus_rect = pygame.Rect(820, 740, 45, 55)     # 속도 + 버튼
speed_factor = 1.0                            # 게임 속도 배율 (1.0 기본)

# --- 사운드 파일 불러오기 ---
sounds = {
    "Q": pygame.mixer.Sound("kick.wav"),
    "W": pygame.mixer.Sound("snare.wav"),
    "E": pygame.mixer.Sound("hihat.wav"),
    "R": pygame.mixer.Sound("bass.wav"),
    "T": pygame.mixer.Sound("tom.wav")
}

# --- 트랙 이름 ---
track_labels = ["Kick", "Snare", "Hihat", "Bass", "Tom"]

# --- 게임 상태 관련 변수 ---
mode = "edit"          # 현재 모드 ('edit', 'game', 'final')
note_speed = 5         # 노트 떨어지는 속도
score = 0              # 점수
combo = 0              # 현재 콤보
result_text = ""       # 판정 텍스트 (Perfect, Good, Miss)
max_combo = 0          # 최대 콤보 저장용
end_timer = None       # 게임 종료 감지용 타이머

# --- 메인 루프 ---
while True:
    screen.fill(BG)  # 배경 초기화

    # ------------------- 편집 모드 -------------------
    if mode == "edit":
        end_timer = None  # 타이머 리셋

        # 그리드 선 그리기
        for i in range(visible_rows + 1):
            y = grid_y + i * tile_size
            for c in range(num_cols):
                x = grid_x + c * tile_size
                rect = pygame.Rect(x, y, tile_size, tile_size)
                pygame.draw.rect(screen, LINE, rect, 1)

        # 선택된 줄 하이라이트
        highlight_index = selected_row - scroll_offset
        if 0 <= highlight_index < visible_rows:
            highlight_rect = pygame.Rect(grid_x, grid_y + highlight_index * tile_size, num_cols * tile_size, tile_size)
            pygame.draw.rect(screen, HIGHLIGHT, highlight_rect, 3)

        # 트랙 키 이름(QWERT) 표시
        for i, key in enumerate(keys):
            text = font.render(key, True, WHITE)
            text_rect = text.get_rect(center=(grid_x + i * tile_size + tile_size / 2, grid_y - 25))
            screen.blit(text, text_rect)

        # 사용자가 입력한 블록 그리기
        for (col, row, color) in blocks:
            if scroll_offset <= row < scroll_offset + visible_rows:
                x = grid_x + col * tile_size
                y = grid_y + (row - scroll_offset) * tile_size
                size = tile_size - 12
                offset = (tile_size - size) // 2
                pygame.draw.rect(screen, color, (x + offset, y + offset, size, size), border_radius=8)

        # 트랙 색상 버튼 (키 안내)
        info_y = grid_y + visible_rows * tile_size + 40
        info_x = 150
        for i, key in enumerate(keys):
            color = TRACK_COLORS[key]
            rect = pygame.Rect(info_x + i * 145, info_y, 120, 45)
            pygame.draw.rect(screen, color, rect, border_radius=10)
            label = font.render(f"{track_labels[i]} ({key})", True, (0, 0, 0))
            label_rect = label.get_rect(center=rect.center)
            screen.blit(label, label_rect)

        # 리듬게임 시작 버튼
        mouse_pos = pygame.mouse.get_pos()
        play_hover = button_rect.collidepoint(mouse_pos)
        play_color = BUTTON_HOVER if play_hover else BUTTON
        pygame.draw.rect(screen, play_color, button_rect, border_radius=12)
        btn_text = font.render("Play Rhythm Game", True, WHITE)
        btn_text_rect = btn_text.get_rect(center=button_rect.center)
        screen.blit(btn_text, btn_text_rect)

        # 속도 조절 버튼 (- / +)
        pygame.draw.rect(screen, SPEED_BTN, minus_rect, border_radius=10)
        pygame.draw.rect(screen, SPEED_BTN, plus_rect, border_radius=10)
        screen.blit(font.render("-", True, WHITE), minus_rect.move(15, 15))
        screen.blit(font.render("+", True, WHITE), plus_rect.move(15, 15))

        # 속도 표시 텍스트
        speed_text = font.render(f"Speed: {speed_factor:.1f}x", True, WHITE)
        speed_rect = speed_text.get_rect(center=(740, 767))
        screen.blit(speed_text, speed_rect)

        # 하단 조작 안내 텍스트
        text = font.render("↑↓ Move | QWERT Add Blocks | Scroll for more rows", True, WHITE)
        text_rect = text.get_rect(center=(560, info_y + 80))
        screen.blit(text, text_rect)

        # --- 이벤트 처리 ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # 버튼 클릭 처리
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):  # 게임 시작 버튼 클릭 시
                    mode = "game"
                    # 입력된 블록을 기반으로 노트 리스트 생성
                    notes = [(col, -row * tile_size * 2, color, keys[col]) for (col, row, color) in blocks]
                    score, combo, result_text, max_combo = 0, 0, "", 0
                    end_timer = None
                    continue
                if minus_rect.collidepoint(event.pos):  # 속도 감소 버튼
                    speed_factor = max(0.5, round(speed_factor - 0.1, 1))
                if plus_rect.collidepoint(event.pos):   # 속도 증가 버튼
                    speed_factor = min(2.0, round(speed_factor + 0.1, 1))

            # 마우스 휠 스크롤 처리
            if event.type == pygame.MOUSEWHEEL:
                scroll_offset = max(0, scroll_offset - event.y)
                if selected_row < scroll_offset:
                    selected_row = scroll_offset

            # 키보드 입력 처리
            if event.type == pygame.KEYDOWN:
                key = pygame.key.name(event.key).upper()
                if event.key == pygame.K_UP:  # ↑키로 위 행 선택
                    selected_row = max(0, selected_row - 1)
                    if selected_row < scroll_offset:
                        scroll_offset -= 1
                elif event.key == pygame.K_DOWN:  # ↓키로 아래 행 선택
                    selected_row += 1
                    if selected_row >= scroll_offset + visible_rows:
                        scroll_offset += 1
                elif key in keys:  # 트랙 키 입력 시 블록 추가
                    col = keys.index(key)
                    color = TRACK_COLORS[key]
                    if not any(b[0] == col and b[1] == selected_row for b in blocks):
                        blocks.append((col, selected_row, color))
                    try:
                        sounds[key].play()  # 즉시 사운드 재생
                    except Exception:
                        print(f"Missing sound file for {key}")

    # ------------------- 리듬게임 모드 -------------------
    elif mode == "game":
        screen.fill((10, 10, 15))  # 배경색 변경 (게임 모드 전용)

        # 판정선(Perfect 라인) 표시
        pygame.draw.line(screen, WHITE, (grid_x, 700), (grid_x + num_cols * tile_size, 700), 3)

        # 노트 이동 및 제거 처리
        remove_list = []
        for i, (col, y, color, note_key) in enumerate(notes):
            x = grid_x + col * tile_size
            rect = pygame.Rect(x + 8, y, tile_size - 16, tile_size - 16)
            pygame.draw.rect(screen, color, rect, border_radius=8)
            notes[i] = (col, y + note_speed * speed_factor, color, note_key)

            if y > 740:  # 화면 아래로 사라지면 Miss 판정
                remove_list.append((col, y, color, note_key))
                result_text = "Miss"
                combo = 0

        # Miss 처리된 노트 제거
        notes = [n for n in notes if n not in remove_list]

        # 키 입력 감지 및 판정 처리
        keys_pressed = pygame.key.get_pressed()
        for key_idx, key in enumerate(keys):
            if keys_pressed[getattr(pygame, f"K_{key.lower()}")]:  # 해당 키를 누를 때
                for n in notes:
                    col, y, color, note_key = n
                    if note_key == key and 670 <= y <= 710:  # Perfect 판정 범위
                        result_text = "Perfect"
                        score += 100
                        combo += 1
                        max_combo = max(max_combo, combo)
                        try:
                            sounds[key].play()
                        except:
                            pass
                        notes.remove(n)
                        break
                    elif note_key == key and (650 <= y < 670 or 710 < y <= 730):  # Good 판정 범위
                        result_text = "Good"
                        score += 50
                        combo += 1
                        max_combo = max(max_combo, combo)
                        try:
                            sounds[key].play()
                        except:
                            pass
                        notes.remove(n)
                        break

        # 점수 및 콤보 표시
        score_text = font.render(f"Score: {score}", True, WHITE)
        combo_text = font.render(f"Combo: {combo}", True, WHITE)
        result_color = GREEN if result_text == "Perfect" else (YELLOW if result_text == "Good" else RED)
        result_display = font.render(result_text, True, result_color)
        screen.blit(score_text, (100, 40))
        screen.blit(combo_text, (100, 70))
        screen.blit(result_display, (500, 40))

        # ESC 안내 문구
        label = font.render("Press ESC to end game", True, WHITE)
        screen.blit(label, (420, 20))

        # 모든 노트가 끝나면 자동으로 결과 화면 전환
        if not notes and end_timer is None:
            end_timer = True
            mode = "final"

        # 이벤트 처리 (ESC로 종료)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                mode = "final"

    # ------------------- 결과 화면 모드 -------------------
    elif mode == "final":
        screen.fill((15, 15, 25))  # 배경 어둡게 변경 (결과 전용 화면)

        # 제목 텍스트
        title = font.render("🎯 Final Results", True, WHITE)
        title_rect = title.get_rect(center=(550, 250))
        screen.blit(title, title_rect)

        # 최종 점수 및 최대 콤보 표시
        score_text = font.render(f"Final Score: {score}", True, GREEN)
        score_rect = score_text.get_rect(center=(550, 340))
        screen.blit(score_text, score_rect)

        combo_text = font.render(f"Max Combo: {max_combo}", True, YELLOW)
        combo_rect = combo_text.get_rect(center=(550, 400))
        screen.blit(combo_text, combo_rect)

        # 편집 모드 복귀 안내
        info = font.render("Press ESC to return to Edit Mode", True, WHITE)
        info_rect = info.get_rect(center=(550, 500))
        screen.blit(info, info_rect)

        # ESC 입력 시 편집 모드로 복귀
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                mode = "edit"

    # --- 화면 업데이트 및 FPS 제어 ---
    pygame.display.flip()  # 화면 새로 고침
    clock.tick(60)         # FPS 60으로 고정
