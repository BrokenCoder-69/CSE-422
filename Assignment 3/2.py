def ascii(char):
    if char == '':
        return 0
    return ord(char)

def utility_function(gene, target, weights):
    result = 0
    n = max(len(gene), len(target))
    for i in range(n):
        if i < len(weights):
            weight_by_id = weights[i]
        else:
            weight_by_id = 1

        if i < len(gene):
            genes = ascii(gene[i])
        else:
            genes = 0

        if i < len(target):
            target_seq = ascii(target[i])
        else:
            target_seq = 0

        result += weight_by_id * abs(genes - target_seq)

    return -result


#pool=neuc,
def minmax(nucleotides, target, weights, is_max, alpha, beta, initial_sequence, booster=None ):

    #No gene remains, final gene calculation, returns result
    if len(nucleotides) == 0:
        return utility_function(initial_sequence , target, weights), initial_sequence


    #Agent 1s turn
    if is_max:
        best_value = float('-inf')      #alpha = -infinite
        best_sequence = ""                 #Yet to store

        # print(best_value)
        # print(best_sequence)

        for i in range(len(nucleotides)):
            picked_gene = nucleotides[i]            #Pick
            remaining_genes = nucleotides[:i] + nucleotides[i+1:]         #rest

            new_weights = weights[:]
            if booster is not None and picked_gene == 'S':
                factor = booster
                for j in range(len(initial_sequence), len(new_weights)):
                    new_weights[j] = new_weights[j] * factor



            value, result = minmax(remaining_genes, target, weights, False, alpha, beta, initial_sequence  + picked_gene, booster)

            # print(value,result)


            if value > best_value:
                best_value = value
                best_sequence = result
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return best_value, best_sequence
    else:
        best_value = float('inf')
        best_sequence = ""
        for i in range(len(nucleotides)):
            picked_gene = nucleotides[i]
            remaining_genes = nucleotides[:i] + nucleotides[i+1:]
            value, result = minmax(remaining_genes, target, weights, True, alpha, beta, initial_sequence  + picked_gene, booster)

            # print(value,result)


            if value < best_value:
                best_value = value
                best_sequence = result

            beta = min(beta, value)
            if beta <= alpha:
                break

        return best_value, best_sequence





nucleotides = input().strip().split(",")
target = input().strip()


student_id = input().strip()
splitted = student_id.split()
student_id = []
for i in splitted:
    student_id.append(int(i))

target_length = len(target)
weights = []

weight_start = len(student_id) - target_length
for i in range(weight_start, len(student_id)):
    weights.append(student_id[i])


booster = int(str(student_id[0]) + str(student_id[1])) / 100

score_no_s, gene_no_s = minmax(nucleotides, target, weights, True, float('-inf'), float('inf'), "")
pool_with_s = nucleotides + ['S']
score_with_s, gene_with_s = minmax(pool_with_s, target, weights, True, float('-inf'), float('inf'), "", booster)

if score_with_s > score_no_s:
    print("YES")
else:
    print("No")
print("With special nucleotide")
print("Best gene sequence generated:", gene_with_s)
print("Utility score:", round(score_with_s, 2))












# A,T,C,G
# CGAT
# 1 5 0 7 2 2 7 1
# No
# With special nucleotide
# Best gene sequence generated: SACGT
# Utility score: -94.65