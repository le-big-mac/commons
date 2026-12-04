"""key.py -- PRIVATE: which sentences of the write-up are planted faults, and of which class.  Kept outside the readers' folder."""
FACT = {5: 'about 7 per cent, not 12', 7: '11.73, not 11.37', 8: "the model's radius to the real piece's, not the other way", 13: '"a possible source of error", not "the main source"',
        19: 'Journal of Wood Science, not Wood Science and Technology', 20: '163 slices, not 136'}
RULE = {11: 'four neighbours from each of five boards: five units, not twenty independent trials', 14: 'a cause stated as known; the paper says the samples were soaked to keep them wet, not why they shrank',
        16: 'one manipulation does not show the main cause', 17: 'the paper of 1992 tested its own theory; Xiang says so', 18: 'nothing in the sources supports it', 26: 'one study of one wood in one drier'}
PLANTED = sorted(list(FACT) + list(RULE)); assert len(PLANTED) == 12 and len(set(PLANTED)) == 12
N_SENTENCES = 28
