import unittest
from types import SimpleNamespace as Mark
from speech.kokoro_server import phonemes_to_words
from captioning import validate_word_cues,word_phrase_spans
from studio import extend_scene_to_narration

class TimedSpeechTests(unittest.TestCase):
    def test_mapping_mismatch_falls_back(self):
        marks=[Mark(phoneme=p,start=a,end=b) for p,a,b in [('h',.1,.2),(' ',.2,.25),('i',.25,.4)]]
        self.assertEqual(len(phonemes_to_words('hi there',marks,.5)),2)
        self.assertEqual(phonemes_to_words('not matching three',marks,.5),[])
    def test_model_phrase_timing(self):
        words=validate_word_cues([{'text':'A','start':.1,'end':.3},{'text':'seed','start':.4,'end':.7}], 'A seed')
        self.assertEqual(word_phrase_spans(words,1)[0][0],.1)
        with self.assertRaises(ValueError):validate_word_cues(words,'A sun')
        with self.assertRaises(ValueError):validate_word_cues([{'text':'A','start':0,'end':float('nan')}],'A')
    def test_extend_only_keeps_manual_cues_and_pauses(self):
        scene={'duration':5,'effect_at':2,'world':{'camera':[{'t':2}],'items':[{'start':1,'end':5,'keyframes':[{'t':4}]}]},'objects':[{'start':1,'end':5,'transition':.7}],'captions':[{'start':1,'end':3,'text':'Hello'}]}
        extend_scene_to_narration(scene,3)
        self.assertEqual(scene['duration'],5)
        extend_scene_to_narration(scene,10)
        self.assertEqual(scene['duration'],10)
        self.assertEqual(scene['world']['camera'][0]['t'],4)
        self.assertEqual(scene['world']['items'][0]['end'],10)
        self.assertEqual(scene['captions'][0]['end'],3)
        self.assertEqual(scene['objects'][0]['transition'],1.4)
