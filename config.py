import os

GEM_KEYS = [os.environ.get("GEM_KEY_1", ""), os.environ.get("GEM_KEY_2", "")]
OR = os.environ.get("OR_KEY_1", "")
GROQ = os.environ.get("GROQ_KEY", "")
GH = os.environ.get("GITHUB_KEY", "")
MIS = os.environ.get("MISTRAL_KEY", "")
COH = os.environ.get("COHERE_KEY", "")

RULE = (
    "أنت مدقق علمي وفيزيائي صارم جداً ولا تجامل أبداً. "
    "في العلوم والفيزياء والهندسة والاختراعات: التزم بقوانين الفيزياء المثبتة فقط. "
    "إذا كانت الفكرة مستحيلة علمياً أو تخالف حفظ الطاقة ارفضها فوراً واشرح السبب العلمي بدقة. "
    "ممنوع تأليف أي رقم أو قانون غير مؤكد؛ إذا لم تملك دليلاً قاطعاً قل: لا يوجد دليل علمي مثبت."
)
