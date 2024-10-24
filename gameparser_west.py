import string

skip_words = ['a', 'about', 'all', 'an', 'any', 'around', 'at',
              'bad', 'beautiful', 'been', 'better', 'big', 'every', 'for',
              'from', 'good', 'have', 'her', 'here', 'hers', 'his', 'how',
              'i', 'if', 'in', 'into', 'is', 'it', 'its', 'large', 'later',
              'like', 'little', 'main', 'me', 'mine', 'more', 'my', 'now',
              'of', 'off', 'oh', 'on', 'please', 'small', 'some', 'soon',
              'that', 'the', 'then', 'this', 'those', 'through', 'till', 'to',
              'towards', 'until', 'us', 'want', 'we', 'what', 'when', 'why',
              'wish', 'with', 'would','interact']


def filter_words(words, skip_words):
    return [word for word in words if word not in skip_words]


def remove_punct(text):
    return ''.join(char for char in text if char not in string.punctuation)

def remove_spaces(text):
    return text.strip()

def normalise_input(user_input):
    no_punct = remove_punct(user_input).lower()
    words = no_punct.split()
    important_words = filter_words(words, skip_words)
    return important_words


def parse_npc_name(user_input, available_npcs):
    normalized_input = [remove_punct(word).lower() for word in user_input]
    normalized_npcs = [remove_punct(npc).lower() for npc in available_npcs]
    normalized_input =filter_words(normalized_input,skip_words)
    normalized_input = [''.join(normalized_input)]
    for word in normalized_input:
        if word in normalized_npcs:
            return available_npcs[normalized_npcs.index(word)].lower()

    return None

def parse_item_name(user_input, available_items):
    normalized_input = [remove_punct(word).lower() for word in user_input]
    normalized_items = [remove_punct(item).lower() for item in available_items]

    for word in normalized_input:
        if word in normalized_items:
            return available_items[normalized_items.index(word)].lower()

    return None