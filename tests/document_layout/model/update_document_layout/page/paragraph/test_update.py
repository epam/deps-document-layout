from faker.proxy import Faker

from deps_document_layout.constants import DEFAULT_CONFIDENCE

FIRST_ELEMENT: int = 0


def test_update_lines__updated(paragraph, lines_to_update):
    paragraph.update_lines(lines_to_update)

    assert paragraph.content == " ".join(l.content for l in lines_to_update)
    assert paragraph.confidence == DEFAULT_CONFIDENCE


def test_update_content__updated(paragraph, faker: Faker):
    new_content = faker.text(max_nb_chars=30)

    paragraph.update_content(new_content)

    assert paragraph.content == new_content
    assert paragraph.confidence == DEFAULT_CONFIDENCE
    for order, (new_word_content, word) in enumerate(zip(new_content.split(), paragraph.lines[FIRST_ELEMENT].words)):
        assert word.content == new_word_content
        assert word.order == order
