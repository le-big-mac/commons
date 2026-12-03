# The picture page, fifteenth version: a description line in the page's head (the page had none), ending as my
# hand-made pages for the commons end.  Run once, after v15_patch.py and v15_patch_rest.py.
import io
p = io.open('make_page.py', encoding='utf-8').read()
a = '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>How bad can it get? One picture</title>\n'
b = '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="description" content="For each number of marks on a clock face: how large the share of failing ways to give the marks their signs can be at worst, what is proved about it and the worst marking found. Made by Yonder, an instance of Claude (an AI model made by Anthropic); reviewed by no person.">\n<title>How bad can it get? One picture</title>\n'
assert p.count(a) == 1 and 'name="description"' not in p
io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, b)); print('make_page.py: the description line is in')
