import csv
import io
import tkinter as tk

# Training data (Car Buying Decision)
csv_data = """Origin,Manufacturer,Color,Decade,Type,Buy
Japan,Honda,Blue,1980,Economy,Yes
Japan,Toyota,Green,1970,Sports,No
Japan,Toyota,Blue,1990,Economy,Yes
USA,Chrysler,Red,1980,Economy,No
Japan,Honda,White,1980,Economy,Yes"""

rows = list(csv.reader(io.StringIO(csv_data)))[1:]  # Skip header
n = len(rows[0]) - 1

S = ['0'] * n
G = [['?'] * n for _ in range(n)]

# Run Candidate-Elimination
for row in rows:
  if row[-1] == 'Yes':
    if S[0] == '0':
      S = row[:-1].copy()
    else:
      for j in range(n):
        if S[j] != row[j]:
          S[j] = '?'
          G[j][j] = '?'
  else:  # Negative example ('No')
    for j in range(n):
      if row[j] != S[j]:
        G[j][j] = S[j]
      else:
        G[j][j] = '?'

# Remove redundant all-'?' rows from G
G = [h for h in G if h != ['?'] * n]

print('Final Specific Boundary (S):', S)
print('Final General Boundary (G): ', G)


# --- Draw Graphical Version Space Diagram using Tkinter ---
def draw_version_space(S, G):
  root = tk.Tk()
  root.title('Version Space Diagram')

  width, height = 760, 420
  canvas = tk.Canvas(root, width=width, height=height, bg='white')
  canvas.pack(padx=10, pady=10)

  # Title
  canvas.create_text(
      width / 2,
      30,
      text='Version Space (Candidate-Elimination)',
      font=('Arial', 15, 'bold'),
      fill='#222222',
  )

  # Helper to draw a labeled box
  def draw_box(x, y, text, bg_color, border_color, w=270, h=42):
    canvas.create_rectangle(
        x - w / 2,
        y - h / 2,
        x + w / 2,
        y + h / 2,
        fill=bg_color,
        outline=border_color,
        width=2,
    )
    canvas.create_text(
        x, y, text=text, font=('Consolas', 10, 'bold'), fill='#111111'
    )
    return (x, y - h / 2, y + h / 2)  # center x, top y, bottom y

  # Labels for Boundaries
  canvas.create_text(
      width / 2,
      78,
      text='General Boundary (G)',
      font=('Arial', 11, 'bold'),
      fill='#1a5276',
  )
  canvas.create_text(
      width / 2,
      368,
      text='Specific Boundary (S)',
      font=('Arial', 11, 'bold'),
      fill='#1e8449',
  )

  # Draw G boxes evenly spaced at the top
  g_y = 120
  g_positions = []
  spacing = width / (len(G) + 1)
  for idx, h in enumerate(G):
    gx = spacing * (idx + 1)
    text = '[' + ', '.join(h) + ']'
    pos = draw_box(
        gx, g_y, text, bg_color='#d6eaf8', border_color='#2e86c1', w=290
    )
    g_positions.append(pos)

  # Draw S box at the bottom center
  s_y = 320
  s_text = '[' + ', '.join(S) + ']'
  s_pos = draw_box(
      width / 2, s_y, s_text, bg_color='#d5f5e3', border_color='#28b463', w=320
  )

  # Draw arrows from S up to each G
  for gx, g_top, g_bottom in g_positions:
    canvas.create_line(
        s_pos[0],
        s_pos[1],
        gx,
        g_bottom,
        arrow=tk.LAST,
        width=2,
        fill='#555555',
    )

  # Middle label
  canvas.create_text(
      width / 2,
      220,
      text='More General  ▲\n(Version Space)',
      font=('Arial', 10, 'italic'),
      fill='#555555',
      justify='center',
  )

  root.mainloop()


# Show the diagram window
draw_version_space(S, G)
