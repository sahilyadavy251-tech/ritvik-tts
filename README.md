# ritvik-tts

Maya 2 Native (Ritvik Hindi male voice) ke audio banane ka automatic pipeline.

Kaise chalta hai:
1. `tts/request.json` me text daalo (voice = Ritvik, lang = hi).
2. File push hote hi GitHub Actions workflow `ritvik-tts` chalu ho jata hai.
3. Wo Hugging Face Space (maya-research/maya2-native-studio) ke `/speak` API se audio banata hai.
4. Result `tts/out/ritvik.wav` aur `tts/out/status.json` me commit ho jata hai.

Model: maya-research/maya2-native (Apache-2.0), voice "Ritvik" — synthetic voice persona.
