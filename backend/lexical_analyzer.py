KEYWORDS = {'int','float','char','double','if','else','for','while','return','void','break','continue','true','false'}
OPERATORS = {'+','-','*','/','%','=','==','!=','<','>','<=','>=','&&','||','!','++','--'}
DELIMITERS = {'(',')','{','}','[',']',';',',','.'}

def is_letter(c): return c.isalpha() or c == '_'
def is_digit(c): return c.isdigit()

def tokenize(source):
    tokens=[]; i=0; n=len(source)
    while i<n:
        c=source[i]
        if c.isspace(): i+=1; continue
        if source.startswith('//',i):
            j=source.find('\n',i); i=n if j==-1 else j+1; continue
        if source.startswith('/*',i):
            j=source.find('*/',i+2)
            if j==-1: tokens.append(('INVALID_COMMENT',source[i:])); break
            i=j+2; continue
        if is_letter(c):
            s=i; i+=1
            while i<n and (is_letter(source[i]) or is_digit(source[i])): i+=1
            lex=source[s:i]; tokens.append(('KEYWORD' if lex in KEYWORDS else 'IDENTIFIER',lex)); continue
        if is_digit(c):
            s=i; i+=1
            while i<n and is_digit(source[i]): i+=1
            typ='INTEGER'
            if i<n-1 and source[i]=='.' and is_digit(source[i+1]):
                typ='DECIMAL'; i+=1
                while i<n and is_digit(source[i]): i+=1
            tokens.append((typ,source[s:i])); continue
        if c=='"':
            s=i; i+=1; escaped=False
            while i<n:
                if escaped: escaped=False
                elif source[i]=='\\': escaped=True
                elif source[i]=='"': i+=1; break
                i+=1
            tokens.append(('STRING' if i<=n and source[i-1:i]=='"' else 'INVALID_STRING',source[s:i])); continue
        op=source[i:i+2]
        if op in OPERATORS: tokens.append(('OPERATOR',op)); i+=2; continue
        if c in OPERATORS: tokens.append(('OPERATOR',c)); i+=1; continue
        if c in DELIMITERS: tokens.append(('DELIMITER',c)); i+=1; continue
        tokens.append(('INVALID',c)); i+=1
    return tokens
