import polib
from deep_translator import GoogleTranslator


def translate_po_file(file_path, target_lang):
    po = polib.pofile(file_path)
    translator = GoogleTranslator(source='auto', target=target_lang)

    print(f"Перекладаю {file_path} на {target_lang}...")
    for entry in po:
        if entry.msgid and not entry.msgstr:
            entry.msgstr = translator.translate(entry.msgid)
            # ПРИБИРАЄМО МІТКУ FUZZY, щоб Django бачив переклад
            if 'fuzzy' in entry.flags:
                entry.flags.remove('fuzzy')

    po.save()
    print("Готово!")


# Шляхи до твоїх файлів (підправ, якщо папки називаються інакше)
translate_po_file('locale/en/LC_MESSAGES/django.po', 'en')
translate_po_file('locale/pl/LC_MESSAGES/django.po', 'pl')
translate_po_file('locale/uk/LC_MESSAGES/django.po', 'uk')