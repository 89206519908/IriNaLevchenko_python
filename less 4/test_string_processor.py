import pytest
from string_processor import StringProcessor

@pytest.mark.parametrize(
        'text, resuit_text',
        [
        ('peace', 'Peace.'), ('Peace', 'Peace.'),
        ('peace and friendship', 'Peace and friendship.')
        ]
)
def test_process_positiv(text, resuit_text):
    processor = StringProcessor()
    assert processor.process(text) == resuit_text

@pytest.mark.parametrize(
        'text, resuit_text',
        [('', '.'), ('   ', '   .')]
)
def test_process_negativ(text, resuit_text):
    processor = StringProcessor()
    assert processor.process(text) == resuit_text