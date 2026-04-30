#컴퓨팅기반문제해결 기말과제


#메인 화면을 위한 리스트 생성
list_start = ['<1> 사용법', '<2> 기존 문서 열기', '<3> 새로운 문서 생성', '<4> 기존 문서 편집', '<5> 기존 문서 삭제', '<6> 프로그램 끝내기']

#메인 화면 
def start():
    print("안녕하세요. 프로그래밍 위키 입니다. 원하시는 항목을 선택해주세요.")
    for i in list_start:
        print(i, end=' ')
    print("\n")
    num = int(input('번호를 입력하세요: '))
    print(f'<{num}>번을 선택하셨군요! \n')
    return num 

#문서 목록 딕셔너리 생성

dic_mem = {
    'HTML': '- 만든 사람: 팀 버너스리 - 설명: 웹사이트의 구조와 내용을 정의할 때 사용합니다. \n',
    'CSS': '- 만든 사람: 하콘 비움 리 - 설명: 웹페이지의 레이아웃과 디자인을 정의할때 사용합니다. \n',
    'Javascript':' - 만든 사람:브랜든 아이크 - 설명: 웹페이지에 동적 기능을 추가할때 사용합니다.  \n',
    'Java': '- 만든 사람: 제임스 고슬링 - 설명: 웹프로그래밍과 안드로이드 애플리케이션 개발에 사용합니다. \n',
    'C': '- 만든 사람: 데니스 리치 - 설명: 운영체제와 하드웨어 제어에 사용합니다. \n',
    'Python': '- 만든 사람: 귀도 반 로섬 - 설명:  인공지능 개발, 업무 자동화에 사용합니다. \n',
    'Swift': '- 만든 사람: 크리스 래트너 - 설명: 애플 기기용 애플리케이션 개발에 사용합니다. \n',
    'Assembly': '- 만든 사람: 캐슬린 부스 - 설명: 임베디드 시스템과 커널 프로그래밍에 사용합니다. \n',
    'R': '- 만든 사람: 로스 이하카, 로버스 젠틀맨 - 설명: 데이터와 통계 분석에 사용합니다. \n',
}

#문서 목록을 출력하는 사용자 정의 함수
def ateez():
    print("문서 목록:|", end='')
    for key in dic_mem:
        print(key, end='|')
    print("\n")

#초기 화면으로 돌아가는 사용자 정의 함수
def back():
    while True:
        print(f'메인 화면으로 돌아갈까요? \n<1> 메인 화면으로 돌아가기 <2> 프로그램 끝내기 \n')
        renew = int(input("번호를 입력해주세요: "))
        if renew == 1:
            print("메인 화면으로 돌아갑니다.\n")
            return True
        elif renew == 2:
            print("프로그램을 종료합니다. ")
            exit()
        else:
            print("잘못된 숫자를 입력했습니다. 다시 입력해주세요. \n")
            continue
        
#프로그램 시작        
while True:
    num = start()
    
#1. 위키 사용법
    if num == 1:
        while True:
            print("위키의 사용법 소개 화면입니다. \n")
            print("1. 시작 화면에서 원하시는 번호를 선택하세요.")
            print("2-1. 만약 <1> 사용법을 선택하셨다면, 위키에 대한 사용법이 출력됩니다. ")
            print("2-2. 만약 <2> 문서 열기를 선택하셨다면, 기존 문서를 열람할 수 있습니다. ")
            print("2-3. 만약 <3> 새로운 문서 생성을 선택하셨다면, 제목과 내용을 입력하여 새로운 문서를 생성할 수 있습니다. ")
            print("2-4. 만약 <4> 문서 편집을 선택하셨다면, 기존 문서를 선택하여 제목과 내용을 편집할 수 있습니다. ")
            print("2-5. 만약 <5> 문서 삭제를 선택하셨다면, 선택한 문서를 삭제합니다. ")
            print("2-6. 만약 <6> 프로그램 끝내기를 선택하셨다면, 위키 프로그램이 종료됩니다. \n")
            back()
            break


#2.선택 문서 열기
    elif num == 2:
        while True:
            print('어떤 문서를 여시겠어요?')
            ateez()
            key = input("열람할 문서 제목을 입력하세요: ")
            if key in dic_mem:
                print(f'제목: {key}')
                print(f'내용: {dic_mem[key]}')
            else:
                print('없는 문서 입니다. 다시 입력해 주세요. \n')
                continue
            back()
            break
        
#3. 문서 생성
    elif num == 3:
        print("문서를 생성합니다. \n")
        new_key = input("생성할 문서의 제목을 입력해주세요: ")
        new_val = input("생성할 문서의 내용을 입력해주세요: ")
        dic_mem[new_key] = new_val
        print("\n")
        print("문서가 성공적으로 생성되었습니다.\n")
        print("현재 문서 목록을 출력합니다. \n")
        ateez()
        back()

        
#4. 문서 편집
    elif num == 4:
        while True: 
            print("어떤 문서를 편집할까요?")
            ateez()
            edit = input("편집할 문서의 제목을 입력해주세요: ")
            if edit in dic_mem:
                print(f'{edit} 문서를 편집합니다. ')
                edit_title = input("바꿀 제목을 입력해주세요: ")
                edit_value = input("바꿀 내용을 입력해주세요: ")
                del dic_mem[edit]
                dic_mem[edit_title] = edit_value
                print("입력하신 내용입니다. \n")
                print(f'제목: {edit_title}')
                print(f'내용: {edit_value} \n')
                back()
                break
            else:
                print("잘못된 입력입니다. 다시 입력하세요. \n")
                continue
        

#5. 문서 삭제
    elif num == 5:
        while True:
            print("어떤 문서를 삭제할까요?")
            ateez()
            delete = input("삭제할 문서를 선택해주세요: ")
            if delete in dic_mem:
                del dic_mem[delete]
                print("문서가 성공적으로 삭제되었습니다. \n")
                print("현재 문서 목록을 출력합니다. \n")
                ateez()
                back()
                break
            else:
                print("없는 문서 입니다. 다시 입력해주세요. \n")
                continue
            
#6. 프로그램 끝내기
    elif num == 6:
        print("프로그램을 종료합니다. ")
        break
    else:
        print("잘못된 숫자를 입력하셨습니다. 다시 입력해 주세요. \n")
        continue