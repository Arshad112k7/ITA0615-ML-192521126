# Training data: [Degree, Experience, PythonSkill, Location, Remote, Selected]
data = [
    ['CS', 'Senior', 'Strong', 'Local', 'Yes', 'Yes'],
    ['CS', 'Mid', 'Strong', 'Local', 'Yes', 'Yes'],
    ['Arts', 'Junior', 'Weak', 'Abroad', 'No', 'No'],
    ['CS', 'Senior', 'Strong', 'Abroad', 'Yes', 'Yes'],
]

# Initialize hypothesis with '0's
h = ['0'] * (len(data[0]) - 1)

for row in data:
  if row[-1] == 'Yes':
    if h[0] == '0':
      h = row[:-1].copy()
    else:
      for j in range(len(h)):
        if h[j] != row[j]:
          h[j] = '?'
    print('Updated H:', h)

print('\nFinal Most Specific Hypothesis:', h)
