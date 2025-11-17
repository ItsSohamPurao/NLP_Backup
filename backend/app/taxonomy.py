"""
Concept taxonomy/hierarchy for NLP concepts.
Defines parent-child relationships for hierarchical edges.
"""

# Define the taxonomy hierarchy
# Format: parent_concept_id -> list of child concept IDs
TAXONOMY = {
    # Root level categories (these don't exist as actual concepts, just logical groupings)
    "_root": ["_basics", "_applications", "_algorithms"],

    # Basics branch
    "_basics": [
        "introduction_to_nlp",
        "origin_history_nlp",
        "stages_in_nlp",
        "ambiguities_english_indian",
        "computational_tools_text_analysis",
        "nltk_and_corpora",
        "uses_of_corpora",
    ],

    # Applications branch
    "_applications": [
        "applications_sentiment_analysis",
        "applications_named_entity_recognition",
        "applications_machine_translation",
        "applications_information_retrieval",
        "applications_question_answering",
        "applications_text_categorization",
        "applications_text_summarization",
    ],

    # Algorithms branch
    "_algorithms": [
        "_preprocessing",
        "_pos_tagging",
        "_parsing",
        "_smoothing",
        "_wsd",
        "_discourse",
        "_corpus_analysis",
        "_lexical_semantics",
        "_ngrams",
    ],

    # Preprocessing sub-branch
    "_preprocessing": [
        "tokenization",
        "tokenization_nltk",
        "stemming_porter",
        "lemmatization",
    ],

    # POS Tagging sub-branch
    "_pos_tagging": [
        "pos_tagging_overview",
        "pos_tagging_rule_based",
        "pos_tagging_hmm_viterbi",
        "pos_tagging_transformation_based",
        "pos_tagging_maxent_crf",
    ],

    # Parsing sub-branch
    "_parsing": [
        "parsers_overview",
        "parsers_top_down_bottom_up",
        "parser_cyk",
    ],

    # Smoothing sub-branch
    "_smoothing": [
        "smoothing_laplace",
        "smoothing_good_turing",
    ],

    # Word Sense Disambiguation sub-branch
    "_wsd": [
        "semantic_ambiguity_wsds",
        "wsd_supervised",
        "wsd_lesk",
    ],

    # Discourse sub-branch
    "_discourse": [
        "pragmatic_discourse_processing",
        "discourse_reference_resolution",
        "anaphora_hobbs_centering",
        "discourse_segmentation_coref",
    ],

    # Corpus Analysis sub-branch
    "_corpus_analysis": [
        "corpus_analysis_frequency",
    ],

    # Lexical Semantics sub-branch
    "_lexical_semantics": [
        "lexical_semantics",
        "lexeme_relations",
        "wordnet_babelnet",
        "lexicon_free_fst",
    ],

    # N-grams sub-branch
    "_ngrams": [
        "ngrams",
        "ngram_perplexity",
    ],
}


def get_hierarchical_edges():
    """
    Generate hierarchical edges from the taxonomy.
    Returns a list of (parent, child) tuples.
    """
    edges = []
    for parent, children in TAXONOMY.items():
        for child in children:
            edges.append((parent, child))
    return edges


def get_all_virtual_nodes():
    """
    Get all virtual nodes (category nodes that don't have actual concepts).
    These are nodes that start with underscore.
    """
    virtual_nodes = set()
    for parent in TAXONOMY.keys():
        if parent.startswith("_"):
            virtual_nodes.add(parent)
    return virtual_nodes


def get_node_label(node_id):
    """
    Get human-readable label for a node (including virtual nodes).
    """
    if not node_id.startswith("_"):
        return None  # Actual concept, will have its own title

    # Virtual nodes - create nice labels
    labels = {
        "_root": "NLP Concepts",
        "_basics": "Fundamentals",
        "_applications": "Applications",
        "_algorithms": "Algorithms & Techniques",
        "_preprocessing": "Text Preprocessing",
        "_pos_tagging": "POS Tagging",
        "_parsing": "Parsing",
        "_smoothing": "Smoothing Techniques",
        "_wsd": "Word Sense Disambiguation",
        "_discourse": "Discourse Analysis",
        "_corpus_analysis": "Corpus Analysis",
        "_lexical_semantics": "Lexical Semantics",
        "_ngrams": "N-grams",
    }
    return labels.get(node_id, node_id.replace("_", " ").title())
