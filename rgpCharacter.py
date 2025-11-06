full_dot = '●'
empty_dot = '○'

def renderStat(stat):
    if stat == 10 :
        return full_dot * 10
    if stat < 10:
        return (full_dot * stat) + (empty_dot * (10 - stat))

def create_character(name, strengh, intelligence, charisma):
    if (not isinstance(name, str)):
        return 'The character name should be a string.'
    if (len(name) > 10):
        return 'The character name is too long.'
    if " " in name:
        return 'The character name should not contain spaces.'
    
    if (not isinstance(strengh, int) or not isinstance(intelligence, int) or not isinstance(charisma, int)):
        return 'All stats should be integers.'
    if (strengh < 1 or intelligence < 1 or charisma < 1):
        return 'All stats should be no less than 1.'
    if (strengh >4 or intelligence >4 or charisma >4):
        return 'All stats should be no more than 4'
    if((strengh + intelligence + charisma ) != 7):
        return 'The character should start with 7 points'
    
    #si tout ok
    return f'{name}\nSTR {renderStat(strengh)}\nINT {renderStat(intelligence)}\nCHA {renderStat(charisma)}'

print(create_character("ren", 4, 2, 1))