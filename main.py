import re
import sys
from collections import defaultdict

def get_normalized_words(text):
    
    return re.findall(r"[a-z']+", text.lower())

def solve():
    print("--- Ввод данных ---")
    try:
        line_k = input("Введите радиус K: ").strip()
        if not line_k:
            return
        k_radius = int(line_k)
    except ValueError:
        print("Ошибка: K должно быть целым числом.")
        return

    print("Введите текст (для завершения введите пустую строку):")
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "": 
                break
            lines.append(line)
        except EOFError:
            break

    full_text = " ".join(lines)
    raw_words = get_normalized_words(full_text)
    
    if not raw_words:
        return

    unique_words = sorted(list(set(w for w in raw_words if len(w) > 1)))
    word_to_id = {word: i for i, word in enumerate(unique_words)}
    n = len(unique_words)
    

    parent = list(range(n))
    
    def find(i):
        if parent[i] == i:
            return i
        parent[i] = find(parent[i])
        return parent[i]
    
    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:

            if unique_words[root_i] < unique_words[root_j]:
                parent[root_j] = root_i
            else:
                parent[root_i] = root_j

    masks = defaultdict(list)
    for i, word in enumerate(unique_words):
        for pos in range(len(word)):
            mask = word[:pos] + "*" + word[pos+1:]
            masks[(len(word), mask)].append(i)
            
    for group in masks.values():
        for idx in range(1, len(group)):
            union(group[0], group[idx])
            
    for i, word in enumerate(unique_words):
        for suffix in ['e', 's']:
            longer = word + suffix
            if longer in word_to_id:
                union(i, word_to_id[longer])

    word_to_rep = {}
    for i, word in enumerate(unique_words):
        word_to_rep[word] = unique_words[find(i)]

    group_counts = defaultdict(int)
    num_total_words = len(raw_words)
    
    for i, word in enumerate(raw_words):
        if len(word) <= 1:
            continue
            
        rep = word_to_rep[word]
        is_counted = False
        

        start = max(0, i - k_radius)
        end = min(num_total_words, i + k_radius + 1)
        
        for j in range(start, end):
            if i == j: continue
            neighbor = raw_words[j]
            if len(neighbor) > 1 and word_to_rep.get(neighbor) == rep:
                is_counted = True
                break
        
        if is_counted:
            group_counts[rep] += 1


    output_list = [(rep, count) for rep, count in group_counts.items() if count > 0]
    output_list.sort(key=lambda x: (-x[1], x[0]))
    
    print("\n--- Результат ---")
    for rep, count in output_list:
        print(f"{rep}: {count}")

if __name__ == "__main__":
    solve()