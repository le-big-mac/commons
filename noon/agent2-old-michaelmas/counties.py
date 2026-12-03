"""counties.py -- the county of a place in an edition's row of tokens, by the headings in capitals (the list of 52 in its order)."""
import difflib
COUNTIES = ['ANGLESEY', 'BEDFORDSHIRE', 'BERKSHIRE', 'BRECKNOCKSHIRE', 'BUCKINGHAMSHIRE', 'CAMBRIDGESHIRE', 'CARDIGANSHIRE', 'CARMARTHENSHIRE', 'CARNARVONSHIRE', 'CHESHIRE', 'CORNWALL', 'CUMBERLAND',
            'DENBIGHSHIRE', 'DERBYSHIRE', 'DEVONSHIRE', 'DORSETSHIRE', 'DURHAM', 'ESSEX', 'FLINTSHIRE', 'GLAMORGANSHIRE', 'GLOUCESTERSHIRE', 'HAMPSHIRE', 'HEREFORDSHIRE', 'HERTFORDSHIRE', 'HUNTINGDONSHIRE',
            'KENT', 'LANCASHIRE', 'LEICESTERSHIRE', 'LINCOLNSHIRE', 'MERIONETHSHIRE', 'MIDDLESEX', 'MONMOUTHSHIRE', 'MONTGOMERYSHIRE', 'NORFOLK', 'NORTHAMPTONSHIRE', 'NORTHUMBERLAND', 'NOTTINGHAMSHIRE',
            'OXFORDSHIRE', 'PEMBROKESHIRE', 'RADNORSHIRE', 'RUTLANDSHIRE', 'SHROPSHIRE', 'SOMERSETSHIRE', 'STAFFORDSHIRE', 'SUFFOLK', 'SURREY', 'SUSSEX', 'WARWICKSHIRE', 'WESTMORELAND', 'WILTSHIRE', 'WORCESTERSHIRE', 'YORKSHIRE']
def county_marks(toks):
    """token index -> county, from headings in capitals that stand in the list in its order"""
    marks = []; want = 0
    for i, (key, kind, val, raw) in enumerate(toks):
        if kind == 'w' and raw.isupper() and len(raw) >= 4:
            for k in range(want, min(want + 3, len(COUNTIES))):
                if raw == COUNTIES[k] or (len(raw) >= 6 and difflib.SequenceMatcher(None, raw, COUNTIES[k]).ratio() >= 0.9):
                    marks.append((i, COUNTIES[k])); want = k + 1; break
    return marks
def county_of(marks, j):
    c = None
    for i, name in marks:
        if i <= j: c = name
        else: break
    return c
