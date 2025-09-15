from itertools import *
#"itertools" the tool I am using for the combinatorics formulas

from collections import Counter
#"Counter" the tool to count the amount of unique values obtained

coin = 2
#number of coin tosses

solo_combo = list(product('TH', repeat=coin))
#Permutations with repetioitions of "T" & "H" for the number of coin tosses

coop_combo = list(product(solo_combo, repeat =2))
#Permutations with repetioitions of solo_combos for the number of players (2)

for combo in coop_combo:
	p1c = combo[0]

	p2c = combo[1]
	i = 1
	while i < len(p1c):
		if p1c[i] == p1c[0]:
			i += 1
			continue
		else:
			break
	else:
		j = 1
		while j < len(p2c):
			if p2c[j] == p2c[0]:
				j += 1
				continue
			else:
				break
		else:
			coop_combo.remove(combo)
#A cycle which runs through all of the coop_combos to eliminate 4 combinations where it is impossible to win or lose (coop_combos: (HH,HH); (HH,TT); (TT,HH); (TT,TT), the same for more coin tosses just with more letters)

scale = list(range(1, coin + 1, 1))
#the list of possition the players can ask for, using range where u1 = 1; un = coin ; d = 1

solo_strat = list(product(scale, repeat =2 ** coin))
#Permutations with repetioitions of number of positions for all solo_combos

coop_strat = list(combinations_with_replacement(solo_strat, 2))
#Combinations with repetitions of number of solo_strats for number of players (2), additionally elimination symetrical strategies

max_probability = 0
all_probabilities = []
#start the counter for maximun probability for the number of tosses and the number of unique probabilitites

for strat in coop_strat:
	count_win = 0
	p1s = strat[0]
	p2s = strat[1]
	print('\n>Now observing the strategy<')
	print('Player-1:', p1s, '\nPlayer-2:', p2s)
	#running all of the coop_strats for each coop_combo

	for combo in coop_combo:

		p1c = combo[0]
		p2c = combo[1]
		#the combination obtained by either player

		p1n = solo_combo.index(p1c)
		p2n = solo_combo.index(p2c)
		#index of the obtained combination from solo_combos ((HH); (HT); (TH); (TT), will be bigger for more coin tosses)

		p1a = p1s[p1n]
		p2a = p2s[p2n]
		#by looking at the strategy of each of the players and run them through the previously obtained combination and seeing the position they are asking for

		p1v = p2c[p1a - 1]
		p2v = p1c[p2a - 1]
		#finding the valuse obtained "T" or "H"

		if(p1v == p2v):
			count_win += 1
			#comparing the 2 obtained valuse and counting the number of victories for the observed strategy

	probability = ((count_win + 2) / 2 ** (2 * coin)) * 100
	print('>Win Probability:', probability,'%<')
	all_probabilities.append(probability)
	#Counting the probability of victory in "%", the reason for having "+2" in the formula is I previously removed the 100% victorious combinations (e.g. (HH,HH)) from coop_combos set to reduce the number of combinations needed to be tested using each strategy

	if probability > max_probability:
		max_probability = probability
print('\nMaximun Probability:', max_probability, '%')
#identifying the maximum probability of victory and printing it

unique_probabilities = Counter(all_probabilities)
for up in unique_probabilities:
	print(up, '%', end=' - ')
	print(unique_probabilities[up], 'coop_strats')
	#identifying all of the unique probabilities, counting the total of each and printing them