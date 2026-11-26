"""Study order, original prompts, and the pinned archive inventory."""

SOURCE_REV = "8ae4b8540769f0d0e5ec0ca3867bb698d18b9df1"
SOURCE_URL = f"https://github.com/srinugsr2020/dsa_problems/blob/{SOURCE_REV}/"
GUIDE = "data structures/README.md"
PACKAGES = tuple(f"Chapter{i}/easy/__init__.py" for i in range(1, 8))

# Slug, title, lead, and a short set of recognition cues.
TOPICS = [
    ("arrays-strings-hashing", "Arrays, strings & hashing",
     "Build the fundamentals: indexed sequences, membership, frequency maps, and prefix totals.",
     [
         ("Lists", "Lists preserve order and support constant-time indexing. A slice includes its start, excludes its end, and copies the selected items."),
         ("Strings", "A string is an immutable sequence. Use it as a whole key for exact ID matching, or iterate if the question is about characters."),
         ("Sets", "A set stores distinct hashable keys. Membership is expected constant time for constant-cost keys; insertion is expected amortized constant time."),
         ("Dictionaries", "Use a dict when you need more than membership: for example a count, last index, or mapping in two directions."),
         ("Prefix totals", "Subtract the total before the start from the total before the end to get a range sum. Prefix frequencies help when negatives make window sums non-monotonic."),
     ]),
    ("two-pointers-sliding-windows", "Two pointers & sliding windows",
     "Use positions to avoid re-scanning: move a boundary only when the invariant tells you it is safe.",
     [
         ("Opposite ends", "When input is sorted, compare the extremes and discard only candidates that cannot meet the target."),
         ("Read and write", "Read every item once and keep a separate write position for the next retained item."),
         ("Fixed vs. variable windows", "For a fixed width, remove the outgoing contribution and add the incoming one. For a variable width, define precisely when to expand or shrink."),
     ]),
    ("sorting-binary-search", "Sorting & binary search",
     "Put items in useful order, then decide which side of a boundary can still contain the answer.",
     [
         ("Search invariant", "State the range that can still contain the answer and stick to either inclusive or half-open bounds."),
         ("Insertion position", "A lower bound is the first position whose value is at least the target. An answer at the end of the sequence is valid."),
         ("Sort keys", "Use a tuple key to express priorities and tie-breakers. Decide whether mutation or a sorted copy is appropriate."),
     ]),
    ("stacks-queues-linked-lists", "Stacks, queues & linked lists",
     "Choose by access order: last in, first in, or explicit links between nodes.",
     [
         ("Stacks and queues", "Use a list for a stack and a deque for a first-in, first-out queue. A monotonic stack keeps only candidates that can still answer a future query."),
         ("Node identity", "Two nodes can carry equal values without being the same node. Save a next pointer before changing a link."),
         ("Fast and slow pointers", "Move one pointer twice as fast to find a middle or detect a cycle. Check the even-length convention before coding."),
     ]),
    ("intervals-heaps-greedy", "Intervals, heaps & greedy algorithms",
     "Keep track of the next best candidate and prove when a local choice is safe.",
     [
         ("Intervals", "Sort by start or finish depending on the goal. Decide whether touching endpoints are considered overlapping."),
         ("Heaps", "Python's heapq is a min-heap. It is useful when repeatedly retrieving the next best item or retaining only the top k candidates."),
         ("Greedy choices", "Give a reason an optimal answer can make your local choice, such as exchanging its first choice for yours without losing quality."),
     ]),
    ("trees-tries-graphs", "Trees, tries & graphs",
     "Model relationships before choosing how to visit, search, or mark nodes.",
     [
         ("Trees", "Use depth-first traversal for subtree state and breadth-first traversal for levels. A binary search tree has an ordering property a general tree does not."),
         ("Tries", "Store one character per edge and use an end marker to distinguish full words from prefixes."),
         ("Graphs", "Keep a visited set when edges can lead back to a node. Breadth-first search finds minimum edge counts in unweighted graphs."),
     ]),
    ("recursion-backtracking-dp", "Recursion, backtracking & dynamic programming",
     "Break a problem into states, explore the choices, and reuse subproblem results when they repeat.",
     [
         ("Recursion", "Name a base case and identify which argument gets closer to it on every call."),
         ("Backtracking", "Make a choice, recurse, and undo it before trying the next branch. Reject invalid partial candidates early."),
         ("Dynamic programming", "Define what each state means, write its transition, and compute states in an order where dependencies are already known."),
     ]),
    ("bit-math-geometry", "Bit manipulation, math & geometry",
     "Use small representations and precise comparisons to simplify numeric problems.",
     [
         ("Bits", "AND tests or masks bits; OR sets them; XOR toggles bits and cancels identical values."),
         ("Math", "Watch zero, negative numbers, and integer division. A repeated deterministic state can reveal a cycle."),
         ("Geometry", "Squared distances preserve the order of ordinary distances without a square root. Cross products can distinguish turns without slopes."),
     ]),
    ("sql", "SQL interview roadmap",
     "Study this separately in a SQL editor. No SQL exercises or worked queries are published in this track yet.",
     [
         ("Joins and aggregation", "Compare INNER JOIN with LEFT JOIN. WHERE filters input rows; HAVING filters groups after GROUP BY."),
         ("Window functions", "Partition and order rows before ranking or calculating running totals. Compare RANK with DENSE_RANK for ties."),
         ("Edge cases", "Check duplicate matches, NULL handling, and whether a date range should include or exclude its endpoints."),
     ]),
    ("system-design", "System design basics",
     "A supplemental roadmap topic from the archive, not a coding exercise set.",
     [
         ("Requirements", "Clarify the main operations, expected traffic and data volumes, and the acceptable latency or availability trade-offs."),
         ("Interfaces and data", "Sketch request flows, choose access patterns before tables, and explain what can be cached or processed asynchronously."),
         ("Failure modes", "Consider retries, duplicate writes, partial failures, and how you would measure service health."),
     ]),
]

# Pattern key -> topic number (1-based), display label, in display order.
PATTERNS = {
    "arrays": (1, "Sequence manipulation"),
    "hash": (1, "Hash maps & sets"),
    "prefix": (1, "Prefix sums & products"),
    "matching": (1, "String matching & encoding"),
    "records": (1, "Record transformations"),
    "pointers": (2, "Two pointers"),
    "window": (2, "Sliding windows"),
    "sorting": (3, "Sorting"),
    "search": (3, "Binary search"),
    "stack": (4, "Stacks & queues"),
    "linked": (4, "Linked lists"),
    "cycle": (4, "Fast & slow pointers"),
    "intervals": (5, "Intervals"),
    "heap": (5, "Heaps & top-k"),
    "greedy": (5, "Greedy algorithms"),
    "backtracking": (7, "Backtracking"),
    "dp": (7, "Dynamic programming"),
    "math": (8, "Math & geometry"),
}

# Path -> (topic number, display label). Tutorial demos are not exercise files.
TUTORIALS = {
    "data structures/arrays.py": (1, "Typed Python arrays"),
    "data structures/collections.py": (4, "Python collections and deque"),
    "data structures/dictionary.py": (1, "Dictionaries"),
    "data structures/heaps.py": (5, "Heaps and worked tutorial examples"),
    "data structures/lists.py": (1, "Lists"),
    "data structures/sets.py": (1, "Sets"),
    "data structures/strings.py": (1, "Strings"),
    "data structures/tuples.py": (3, "Tuples and ordering"),
    "python_basics/strings.py": (1, "Python string basics (mirror of the strings guide)"),
}

# Algorithm demos embedded in tutorials, not separate exercise files.
TUTORIAL_DEMOS = {
    4: [
        ("data structures/collections.py", "Sliding-window maximum with a deque", "#L199"),
        ("data structures/collections.py", "Least-recently-used cache with OrderedDict", "#L469"),
    ],
    5: [
        ("data structures/heaps.py", "Running median", "#L439"),
        ("data structures/heaps.py", "K closest points", "#L481"),
        ("data structures/heaps.py", "Task scheduling with a cooldown", "#L501"),
        ("data structures/heaps.py", "Merge k sorted lists", "#L541"),
    ],
}


def rows(text):
    return [tuple(part.strip() for part in line.split("|")) for line in text.strip().splitlines()]


# Anchor | pattern | title | original synopsis | one or more tracked files
ARCHIVE = rows("""
move-zeroes|pointers|Move zeroes|Shift zero values to the end in place without changing the order of the other entries.|Chapter1/easy/move_zeroes.py
dedupe-sorted-array|pointers|Compact a sorted array|Keep one copy of each value at the front of a sorted array and report the length of that prefix.|Chapter1/easy/remove_duplicates_sorted_array.py
reverse-string|pointers|Reverse a character array|Reverse the order of a mutable character sequence without making a second array.|Chapter1/easy/reverse_string.py
sorted-two-sum|pointers|Two sum in a sorted array|Find the two zero-based positions in a sorted integer array whose values add to the target.|Chapter1/easy/two_sum.py
valid-palindrome|pointers|Check a normalized palindrome|Check whether a phrase reads the same from both ends after ignoring case and non-alphanumeric characters.|Chapter1/easy/valid_palindrome.py
four-sum|pointers|Four sum|Find all distinct quadruplets whose values total the target, using four different positions.|Chapter1/hard/four_sum.py
minimum-window|window|Minimum covering substring|Find the shortest substring that covers the required characters, including their required counts.|Chapter1/hard/minimum_window_substring.py|data structures/strings/sliding_window/medium_minimum_window_substring.py
concatenated-words|window|Find concatenations of all words|Locate starts where every word occurrence from an equal-width word list appears consecutively in any order.|Chapter1/hard/substring_with_concatenation_of_words.py
trapping-rain|pointers|Trapping rain water|Given the heights of unit-width columns, compute the total water retained between them.|Chapter1/hard/trapping_rain_water.py
max-water-container|pointers|Largest water container|Choose two vertical lines that maximize the product of their separation and the shorter height.|Chapter1/medium/container_with_most_water.py
partition-labels|greedy|Partition labels|Split a string into as many pieces as possible while keeping every letter within just one piece.|Chapter1/medium/partition_labels.py
sort-colors|sorting|Sort three colors|Reorder an array of three category values in place so like categories appear in the requested order.|Chapter1/medium/sort_colors.py
sorted-squares|pointers|Squares of a sorted array|Return all squared values in sorted order when the original sorted array can contain negatives.|Chapter1/medium/squares_of_sorted_array.py
three-sum|pointers|Three sum|Find distinct value triples at separate positions that add to zero.|Chapter1/medium/three_sum.py
contains-duplicate|hash|Contains duplicate|Determine whether an integer array contains the same value at more than one position.|Chapter2/easy/contains_duplicate.py
first-unique-character|hash|First unique character|Return the index of the earliest character that occurs exactly once, or signal that there is none.|Chapter2/easy/first_unique_character.py|data structures/strings/hashmap/easy_first_non_repeating_character.py
happy-number|cycle|Happy number|Repeatedly add the squares of the digits. Decide whether the sequence reaches 1 or cycles.|Chapter2/easy/happy_number.py|Chapter4/easy/happy_number.py
array-intersection|hash|Unique array intersection|Return the distinct values common to two arrays. The guide also lists a sorted-input variant.|Chapter2/easy/intersection_of_two_arrays.py
jewels-and-stones|hash|Jewels and stones|Count items whose case-sensitive type is present in a list of prized types.|Chapter2/easy/jewel_and_stone.py
valid-anagram|hash|Valid anagram|Decide whether two strings contain the same characters with the same multiplicities.|Chapter2/easy/valid_anagram.py|data structures/strings/hashmap/easy_is_anagram.py
word-pattern|hash|Word pattern|Check that pattern symbols and words correspond one-to-one across all positions.|Chapter2/easy/word_pattern.py|data structures/strings/hashmap/medium_word_pattern.py
lfu-cache|hash|Least-frequently-used cache|Implement a bounded cache that evicts the least frequently accessed item and breaks ties by recency.|Chapter2/hard/lfu_cache.py
longest-duplicate-substring|matching|Longest repeated substring|Find a longest substring with at least two starting positions; the occurrences may overlap.|Chapter2/hard/longest_duplicate_substring.py
design-hashmap|hash|Build a hash map|Implement insertion, lookup, and removal without using a built-in hash table.|Chapter2/medium/design_hashmap.py
short-url-codec|hash|Short URL codec|Design a mapping from URLs to short aliases and resolve those aliases back to the original URLs.|Chapter2/medium/encode_decode_tinyurl.py
four-sum-count|hash|Count four-array sum combinations|Count index choices taking one entry from each of four arrays so the four values sum to zero.|Chapter2/medium/four_sum_ii.py
group-anagrams|hash|Group anagrams|Bucket words by whether they are rearrangements of the same multiset of characters.|Chapter2/medium/group_anagrams.py
longest-consecutive|hash|Longest consecutive sequence|Find the length of the longest run of consecutive integer values in unsorted input.|Chapter2/medium/longest_consecutive_sequence.py
longest-unique-substring|window|Longest substring without repeats|Measure the longest contiguous string segment with no repeated character.|Chapter2/medium/longest_substring_without_repeating.py
subarray-sum|prefix|Count subarrays summing to k|Count contiguous, nonempty integer ranges with sum k, including ranges with negatives.|Chapter2/medium/subarray_sum_equals_k.py
top-k-frequent|heap|Top k frequent elements|Select the k values with the highest occurrence counts.|Chapter2/medium/top_k_frequent_elements.py
linked-intersection|linked|Intersection of linked lists|Find the first node shared by identity between two lists, if their tails ever join.|Chapter3/easy/intersection_of_two_linked_lists.py
linked-cycle|cycle|Linked-list cycle|Determine whether following next links from the head eventually revisits a node.|Chapter3/easy/linked_list_cycle.py|Chapter4/easy/linked_list_cycle.py
merge-sorted-linked-lists|linked|Merge two sorted linked lists|Combine nodes from two ordered chains into one sorted chain.|Chapter3/easy/merge_two_sorted_lists.py
middle-linked-list|cycle|Middle of a linked list|Find the center node of a singly linked list; try both conventions for an even node count.|Chapter3/easy/middle_of_linked_list.py|Chapter4/easy/middle_of_linked_list.py
palindrome-linked-list|cycle|Palindrome linked list|Determine whether a chain's values match when read in reverse order.|Chapter3/easy/palindrome_linked_list.py|Chapter4/easy/palindrome_linked_list.py
dedupe-sorted-linked-list|linked|Deduplicate a sorted linked list|Remove redundant nodes so each distinct value occurs once in an ordered chain.|Chapter3/easy/remove_duplicates_sorted_list.py
remove-linked-values|linked|Remove matching linked-list nodes|Unlink every node with the specified value and return the possibly changed head.|Chapter3/easy/remove_linked_list_elements.py
reverse-linked-list|linked|Reverse a linked list|Reverse the direction of the next links and return the new head.|Chapter3/easy/reverse_linked_list.py
nearby-duplicate|window|Contains nearby duplicate|Check whether equal values occur at two positions at most k steps apart.|Chapter5/easy/contains_nearby_duplicate.py
max-average-window|window|Maximum fixed-window average|Find the largest average among all contiguous windows of exactly k elements.|Chapter5/easy/max_average_subarray.py
max-vowels-window|window|Maximum vowels in a fixed window|Find how many vowels the best length-k substring contains.|Chapter5/easy/max_vowels_in_substring.py|data structures/strings/sliding_window/easy_max_vowels_fixed_window.py
minimum-score-spread|sorting|Minimum spread among k scores|Choose k scores so the difference between the largest and smallest selected scores is minimized.|Chapter5/easy/min_difference_k_scores.py
binary-search|search|Binary search|Find a target's index in a sorted array of distinct values, or report its absence.|Chapter6/easy/binary_search.py
search-insert-position|search|Search insert position|Find the index of a target in a sorted array, or where it would be inserted to preserve order.|Chapter6/easy/search_insert_position.py
baseball-game|stack|Baseball scoring log|Process score entries and commands that add, double, or cancel recent scores, then total the remaining scores.|Chapter7/easy/baseball_game.py
next-greater-element|stack|Next greater element|For each queried value, find the first greater value to its right in the reference array.|Chapter7/easy/next_greater_element.py
valid-parentheses|stack|Valid parentheses|Check that brackets of different types are properly matched and nested.|Chapter7/easy/valid_parenthesis.py|data structures/strings/stack/easy_valid_parenthesis.py
generate-parentheses|backtracking|Generate parentheses|Generate every well-formed arrangement of n pairs of parentheses.|data structures/strings/back_tracking/medium_generate_parenthesis.py
phone-letter-combinations|backtracking|Phone keypad combinations|List the strings you can form by picking one keypad letter for each given digit.|data structures/strings/back_tracking/medium_letter_combination_phone.py
longest-common-subsequence|dp|Longest common subsequence|Measure the longest sequence that occurs in both strings in order, even when its letters are not adjacent.|data structures/strings/dynamic_programmings/medium_longest_common_subsequence.py
longest-palindromic-substring|dp|Longest palindromic substring|Find a longest contiguous palindrome. The archived reference uses center expansion.|data structures/strings/dynamic_programmings/medium_longest_palindromic_substring.py
palindrome-buildable|greedy|Longest buildable palindrome|Find the maximum palindrome length obtainable by rearranging some or all of the input characters.|data structures/strings/greedy/easy_longest_palindrome_buildable.py
isomorphic-strings|hash|Isomorphic strings|Check whether a bijective renaming of characters transforms one string into the other.|data structures/strings/hashmap/medium_isomorphic_strings.py
substring-search|matching|Find a substring|Locate the first occurrence of a pattern in text. The KMP reference also shows how to find all occurrences.|data structures/strings/pattern_matching/easy_strstr_first_occurrence.py|data structures/strings/pattern_matching/medium_kmp_search.py
string-list-codec|matching|Encode and decode strings|Serialize a list of strings so empty strings and embedded delimiters survive decoding.|data structures/strings/prefix_suffix/medium_encode_decode_strings.py
repeated-substring|matching|Repeated substring pattern|Decide whether the whole string is made by repeating a shorter unit at least twice.|data structures/strings/prefix_suffix/medium_repeated_substring_pattern.py
character-replacement|window|Longest uniform substring after replacements|Find the longest segment that can become all one character using at most k replacements.|data structures/strings/sliding_window/medium_character_replacement.py
longest-k-distinct|window|Longest substring with at most k distinct characters|Find the length of a longest segment that uses no more than k distinct characters.|data structures/strings/sliding_window/medium_longest_k_distinct.py
simplify-path|stack|Simplify a Unix path|Normalize an absolute path by removing redundant separators and resolving dot segments.|data structures/strings/stack/medium_simplify_unix_path.py
""")

# Missing paths are guide entries, not deployed solutions. Map them to existing
# cards when possible; a new card also supplies its pattern, title, and prompt.
GUIDE_ENTRIES = rows("""
lists/array_manipulation/easy_reverse_list_copy.py|reverse-list-copy|arrays|Reverse a list copy|Return a reversed list without altering the input.
lists/array_manipulation/easy_rotate_right_by_k.py|rotate-list|arrays|Rotate a list right by k|Move each element k positions to the right in place, wrapping at the end.
lists/array_manipulation/easy_running_sum.py|running-sum|prefix|Running sum|Replace each output position with the sum through that position in the input.
lists/array_manipulation/easy_majority_element.py|majority-element|arrays|Majority element|Identify the value that occurs more than half the time.
lists/array_manipulation/easy_best_time_buy_sell_stock.py|one-stock-trade|greedy|Best single stock trade|Find the largest possible profit from buying once and selling on a later day.
lists/array_manipulation/medium_find_all_duplicates.py|find-all-duplicates|arrays|Find all duplicate values|Return the repeated values in a bounded integer array.
lists/array_manipulation/medium_sort_colors_dutch_flag.py|sort-colors
lists/array_manipulation/medium_maximum_subarray_kadane.py|max-subarray|dp|Maximum subarray|Find the highest sum obtainable from a nonempty contiguous segment.
lists/hashmap/easy_contains_duplicate.py|contains-duplicate
lists/hashmap/easy_two_sum_indices.py|unsorted-two-sum|hash|Two sum in unsorted input|Find positions for a pair that adds to a target without relying on sorted input; one guide variant only asks if the pair exists.
lists/hashmap/medium_longest_consecutive_sequence.py|longest-consecutive
lists/hashmap/medium_subarray_sum_equals_k.py|subarray-sum
lists/hashmap/medium_top_k_frequent_elements.py|top-k-frequent
lists/prefix_suffix/easy_range_sum_queries.py|range-sum-queries|prefix|Range sum queries|Answer repeated questions about the total over a range in a fixed array.
lists/prefix_suffix/easy_find_pivot_index.py|pivot-index|prefix|Find a pivot index|Find an index where the sum strictly to its left equals the sum strictly to its right.
lists/prefix_suffix/medium_product_except_self.py|product-except-self|prefix|Product except self|For every position, multiply all the values except the one at that position.
lists/sliding_window/easy_first_negative_in_window.py|first-negative-window|window|First negative in each window|Report the earliest negative value in every contiguous length-k window, when one exists.
lists/sliding_window/easy_max_average_fixed_window.py|max-average-window
lists/sliding_window/medium_longest_substring_no_repeat.py|longest-unique-substring
lists/sliding_window/medium_min_size_subarray_sum.py|min-size-subarray|window|Minimum length with a target sum threshold|Find the shortest contiguous segment of positive integers whose sum reaches or exceeds a target.
lists/sliding_window/medium_max_consecutive_ones_flip_k.py|flip-k-ones|window|Longest run of ones after k flips|Find the longest segment that becomes all ones after flipping at most k zeroes.
lists/two_pointers/easy_merge_two_sorted_lists.py|merge-sorted-arrays|pointers|Merge two sorted arrays|Use two read positions to merge ordered Python lists into one ordered sequence.
lists/two_pointers/easy_move_zeroes.py|move-zeroes
lists/two_pointers/easy_remove_duplicates_sorted.py|dedupe-sorted-array
lists/two_pointers/easy_remove_element_in_place.py|remove-value-array|pointers|Remove a value in place|Compact an array so its retained prefix excludes every instance of the given value.
lists/two_pointers/easy_squares_of_sorted_array.py|sorted-squares
lists/two_pointers/medium_container_with_most_water.py|max-water-container
lists/two_pointers/medium_three_sum.py|three-sum
lists/two_pointers/medium_trapping_rain_water.py|trapping-rain
strings/hashmap/easy_is_anagram.py|valid-anagram
strings/hashmap/easy_first_non_repeating_char.py|first-unique-character
strings/hashmap/medium_isomorphic_strings.py|isomorphic-strings
strings/hashmap/medium_word_pattern.py|word-pattern
strings/sliding_window/easy_max_vowels_fixed_window.py|max-vowels-window
strings/sliding_window/medium_character_replacement.py|character-replacement
strings/sliding_window/medium_longest_k_distinct.py|longest-k-distinct
strings/sliding_window/medium_minimum_window_substring.py|minimum-window
strings/stack/easy_valid_parentheses.py|valid-parentheses
strings/stack/medium_simplify_unix_path.py|simplify-path
strings/two_pointers/easy_valid_palindrome_normalized.py|valid-palindrome
strings/two_pointers/easy_longest_common_prefix.py|common-prefix|pointers|Longest common prefix|Find the longest starting segment shared by every input string.
strings/two_pointers/medium_reverse_words_trim_spaces.py|reverse-words|pointers|Reverse words and normalize spacing|Reverse the order of words and join them with single spaces.
strings/greedy/easy_longest_palindrome_buildable.py|palindrome-buildable
strings/pattern_matching/easy_strstr_first_occurrence.py|substring-search
strings/pattern_matching/medium_kmp_search.py|substring-search
strings/prefix_suffix/medium_repeated_substring_pattern.py|repeated-substring
strings/prefix_suffix/medium_encode_decode_strings.py|string-list-codec
strings/string_backspace_compare.py|backspace-compare|stack|Compare strings with backspaces|Apply editing keystrokes to both inputs and compare their final text.
strings/string_decode_nested_repeats.py|decode-repeats|stack|Decode nested repeats|Expand repeated groups in an encoded string, including groups nested inside other groups.
strings/string_find_anagram_indices.py|anagram-indices|window|Find anagram start indices|Find the starts of windows that have the same character counts as the pattern.
strings/string_group_anagrams.py|group-anagrams
strings/string_is_rotation_of_another.py|string-rotation-check|matching|Check string rotation|Determine whether moving some prefix of one string to its end yields the other.
strings/string_longest_unique_substring.py|longest-unique-substring
strings/string_min_remove_to_make_parentheses_valid.py|remove-invalid-parentheses|stack|Remove the fewest invalid parentheses|Delete as few parentheses as possible to leave a balanced string.
strings/string_rotate_by_k.py|rotate-string|arrays|Rotate a string by k|Shift the characters cyclically by k positions.
strings/string_run_length_encode.py|run-length-codec|matching|Run-length encoding|Represent consecutive identical characters by their character and run length, and decode the representation.
strings/string_stream_first_unique.py|stream-first-unique|stack|First unique character in a stream|After each incoming character, report the earliest character that has appeared only once so far.
strings/string_valid_palindrome_one_deletion.py|palindrome-one-deletion|pointers|Palindrome with one deletion|Determine whether omitting at most one character makes the string a palindrome.
dictionary/counting/easy_word_frequency_map.py|word-frequencies|hash|Word frequency map|Build a mapping from each word to its occurrence count.
dictionary/counting/easy_anagram_check.py|valid-anagram
dictionary/counting/easy_char_count_map.py|character-frequencies|hash|Character frequency map|Count every character and identify a most common one.
dictionary/counting/medium_top_k_frequent_words.py|top-k-words|heap|Top k frequent words|Return the most frequent words with a defined order for ties.
dictionary/counting/medium_subarray_sum_k.py|subarray-sum
dictionary/counting/medium_frequency_of_frequency.py|frequency-distribution|hash|Frequency of frequencies|Group distinct keys by how often they occur, and count the size of each group.
dictionary/counting/medium_continuous_subarray_sum_divisible_k.py|divisible-range|prefix|Subarray with a sum divisible by k|Determine whether a qualifying contiguous segment has a total divisible by k.
dictionary/lookup/easy_first_unique_character_index.py|first-unique-character
dictionary/lookup/easy_two_sum.py|unsorted-two-sum
dictionary/lookup/easy_valid_parentheses.py|valid-parentheses
dictionary/lookup/medium_randomized_set.py|randomized-set|hash|Randomized set|Design a set supporting insertion, removal, and uniform selection from its current values.
dictionary/lookup/medium_lru_cache.py|lru-cache|hash|Least-recently-used cache|Evict the least recently accessed entry when inserting into a full cache.
dictionary/lookup/medium_time_based_key_value_store.py|time-based-store|search|Time-based key-value store|Look up the most recent value for a key at or before a specified timestamp.
dictionary/lookup/medium_four_sum_count.py|four-sum-count
dictionary/transformations/easy_invert_dictionary_unique_values.py|invert-dictionary|records|Invert a dictionary|Swap each key and value when every original value is unique.
dictionary/transformations/medium_flatten_nested_dictionary.py|flatten-dictionary|records|Flatten a nested dictionary|Express a nested mapping as a flat mapping keyed by dot-separated paths.
dictionary/transformations/medium_pivot_records.py|pivot-records|records|Pivot records|Rearrange flat records into a nested mapping indexed by selected fields.
dictionary/transformations/medium_deep_merge_dicts.py|deep-merge|records|Deep-merge dictionaries|Combine mappings and reconcile overlapping keys recursively.
dictionary/transformations/medium_unflatten_dictionary.py|unflatten-dictionary|records|Unflatten a dictionary|Rebuild nested levels from a flat map of dot-separated paths.
dictionary/grouping/easy_group_records_by_field.py|group-records|records|Group records by field|Collect records into buckets based on a shared field value.
dictionary/grouping/medium_aggregate_by_group.py|aggregate-groups|records|Aggregate records by group|Compute per-group totals, counts, and averages from a collection of records.
dictionary/grouping/medium_group_anagrams.py|group-anagrams
dictionary/grouping/medium_running_aggregate_stream.py|streaming-aggregates|records|Running aggregates by group|Update group summaries as each record arrives.
dictionary/merging/easy_merge_sum_dictionaries.py|merge-dictionary-sums|records|Merge and sum dictionaries|Combine numeric maps by adding values that share a key.
dictionary/merging/easy_dict_diff.py|dictionary-diff|records|Compare dictionaries|Identify added, removed, and changed entries in two flat mappings.
dictionary/merging/easy_left_join_records.py|left-join-records|records|Left-join records in Python|Match records on a key while retaining every left-side row, including unmatched ones.
dictionary/merging/medium_inner_join_records.py|inner-join-records|records|Inner-join records in Python|Combine rows only for pairs whose join keys match.
dictionary/merging/medium_full_outer_join_records.py|full-join-records|records|Full outer join in Python|Keep matches and unmatched rows from either collection.
sets/hashset/easy_contains_duplicate.py|contains-duplicate
sets/hashset/easy_remove_duplicates_preserve_order.py|ordered-dedupe|hash|Remove duplicates while preserving order|Keep the first occurrence of each value in the sequence.
sets/hashset/easy_happy_number.py|happy-number
sets/hashset/easy_two_sum_complement.py|unsorted-two-sum
sets/hashset/medium_longest_consecutive_sequence.py|longest-consecutive
sets/hashset/medium_first_recurring_element.py|first-recurring|hash|First recurring element|Read a stream until you encounter the first item that has been seen before.
sets/set_ops/easy_intersection_of_two_lists.py|array-intersection
sets/set_ops/easy_is_subset.py|subset-check|hash|Subset check|Determine whether every distinct value from one input also occurs in the other.
sets/set_ops/easy_symmetric_difference.py|symmetric-difference|hash|Symmetric difference|Find the values that occur in one collection but not both.
sets/set_ops/medium_missing_elements_in_range.py|missing-in-range|hash|Find missing values in a range|Identify the integers in a specified range that never appear in the input.
sets/two_pointers/easy_intersection_sorted_two_lists.py|array-intersection
sets/two_pointers/medium_three_sum_unique_triplets.py|three-sum
sets/sliding_window/medium_contains_nearby_duplicate.py|nearby-duplicate
sets/sliding_window/medium_longest_unique_subarray.py|longest-unique-subarray|window|Longest subarray of distinct values|Find the longest contiguous segment of an array with no repeated values.
sets/sliding_window/medium_min_window_k_distinct.py|min-k-distinct|window|Shortest window with k distinct values|Find a shortest contiguous segment that contains at least k distinct values.
tuples/sorting/easy_sort_records_by_score_then_name.py|sort-records|sorting|Sort by score then name|Order tuple records by score and use the name as a secondary key.
tuples/hashmap/medium_equivalent_domino_pairs.py|equivalent-dominoes|hash|Equivalent domino pairs|Count pairs of dominoes that match even if one is flipped.
tuples/unpacking/easy_closest_point_to_origin.py|closest-point|math|Closest point to the origin|Select a point that minimizes distance to the origin.
tuples/intervals/medium_merge_intervals.py|merge-intervals|intervals|Merge intervals|Coalesce overlapping intervals into a set of disjoint ranges.
""")
