
def introduce_manager():
    return '저는 팀장입니다. 팀을 이끌고 있습니다.'

def introduce_developer():
    return '저는 개발자입니다. LLM 서비스를 개발하고 있습니다.'


company = '주식회사 CAPYBARA'



def record_attendance(name, time):
    return f'{name}님이{time}에 출근했습니다.'

def record_leave(name, time):
    return f'{name}님이{time}에 퇴근했습니다.'


print(record_attendance('카피바라','9:00'))
print(record_leave('카피바라','18:00'))


