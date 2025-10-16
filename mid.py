import tkinter as tk
from tkinter import filedialog

def new_file():
    text_area.delete("1.0", tk.END)

def open_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        with open(file_path, "r") as file:
            text_area.delete("1.0", tk.END)
            text_area.insert(tk.END, file.read())

def save_file():
    if hasattr(save_file, 'file_path'):
        file_path = save_file.file_path
    else:
        file_path = filedialog.asksaveasfilename()
        save_file.file_path = file_path
    
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get("1.0", tk.END))

def save_as_file():
    file_path = filedialog.asksaveasfilename()
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get("1.0", tk.END))

def exit_app():
    root.quit()

def undo():
    try:
        text_area.edit_undo()
    except tk.TclError:
        pass

def redo():
    try:
        text_area.edit_redo()
    except tk.TclError:
        pass

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def select_all():
    text_area.tag_add("sel", "1.0", tk.END)
    text_area.mark_set(tk.INSERT, tk.END)
    text_area.see(tk.INSERT)

root = tk.Tk()
root.title("메모장")

# 텍스트 편집 영역 (Text 위젯) 생성
text_area = tk.Text(root, wrap=tk.WORD, undo=True)  # wrap=tk.WORD는 텍스트가 줄 바꿈되도록 설정
text_area.pack(expand=tk.YES, fill=tk.BOTH)  # expand와 fill로 화면 크기에 맞춰 확장

# 메뉴 바 생성
menu_bar = tk.Menu(root)

# 파일 메뉴 생성
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="새로 만들기", command=new_file)
file_menu.add_command(label="열기", command=open_file)
file_menu.add_command(label="저장", command=save_file)
file_menu.add_command(label="다른 이름으로 저장", command=save_as_file)
file_menu.add_separator()
file_menu.add_command(label="종료", command=exit_app)

# 편집 메뉴 생성
edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="실행 취소", command=undo)
edit_menu.add_command(label="다시 실행", command=redo)
edit_menu.add_separator()
edit_menu.add_command(label="잘라내기", command=cut)
edit_menu.add_command(label="복사", command=copy)
edit_menu.add_command(label="붙여넣기", command=paste)
edit_menu.add_separator()
edit_menu.add_command(label="모두 선택", command=select_all)

# 메뉴 바에 파일 메뉴 추가
menu_bar.add_cascade(label="파일", menu=file_menu)
menu_bar.add_cascade(label="편집", menu=edit_menu)

# 메뉴 바를 메인 윈도우에 설정
root.config(menu=menu_bar)

root.mainloop()
