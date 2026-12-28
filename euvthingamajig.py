import matplotlib.pyplot as poop

# questions
while True:
    try:
        euvpower = float(input("how many watts should the EUV power be? realistically around 600–1000W but you can choose whatever: "))
        break
    except ValueError:
        print("buddy, that is text. can you multiply text? (i am ignoring crazy things like algebra.)")

while True:
    try:
        reflectivity = float(input("what % is the reflectivity of each mirror? realistically they'd be different, but this is a simplified version: "))
        if 0 <= reflectivity <= 100:
            break
        print("that would not work. can you choose a number between 0 and 100?")
    except ValueError:
        print("buddy, that is text. can you multiply text? (i am ignoring crazy things like algebra.)")

while True:
    try:
        noofmirrors = int(input("how many mirrors should there be? "))
        if noofmirrors >= 0:
            break
        print("i dont believe thats possible...try again.")
    except ValueError:
        print("im glad youve discovered how to make fractions of a mirror. sadly, we cannot use fractions of a mirror. try again")

# now its graphing time!

# fixed: was []
noofmirrorslist = [0] # records power before any mirrors have absorbed their bit of the light
euvpowerlist = [euvpower] # to start with og power (below)

currentpower = euvpower

# calculate the power after each mirror/the maths section
for mirror in range(noofmirrors):
    currentpower = currentpower * (reflectivity / 100)

    noofmirrorslist.append(mirror + 1) 
    euvpowerlist.append(currentpower) 

# get final answer
result = euvpowerlist[-1] 
percentageloss = ((euvpower - result) / euvpower) * 100 # this is a nice new addition

print(f"{result:.6f} watts is the total EUV output. yay!")

# tbh, ill be so fr, i have NO clue (little clue) about making
# graphs all pretty and whatevered. so i did have to chat bibity
# my way through that part :(

# however, do not be sad, as the actual calculations above
# were all me! the main bulk of the program was written by me,
# unaffected by da bibity.

# create the graph...theyre emo now!!
poop.style.use("dark_background")
fig, ax = poop.subplots(figsize=(10, 6))

# ow my eyes this is too much dark mode
fig.patch.set_facecolor("#000000")
ax.set_facecolor("#000000")

# I WANT PURPLE 
ax.plot(
    noofmirrorslist,
    euvpowerlist,
    marker="*",
    color="#E100FF", # graph line colour
    markerfacecolor="#000000",
    markeredgecolor="#FFFFFF",
    linewidth=2.5,
    markersize=12
)

# axis labels
ax.set_xlabel("number of mirrors", color="#D580FF")
ax.set_ylabel("remaining EUV power (W)", color="#D580FF")

# title
ax.set_title(
    "overall EUV powerloss through mirrors",
    color="#E100FF"
)

# grid!!: itty bitty porpol
ax.grid(True, color="#7400A8", alpha=0.65)

# make the numbers on the axes purple too
ax.tick_params(colors="#D580FF")

# make the borders of the graph purple
for spine in ax.spines.values():
    spine.set_color("#BF00FF")

# final output annotation
ax.text(
    0.40, 0.95,
    f"{result:.6f} watts is the total EUV output after everything. yay!",
    transform=ax.transAxes,
    verticalalignment="top",
    color="#FFFFFF",
    fontsize=10,
    bbox=dict(
        facecolor="#16001F",
        edgecolor="#BF00FF",
        boxstyle="square"
    )
)

# percentage loss annotation
ax.text(
    0.65, 0.90,
    f"total EUV power loss: {percentageloss:.2f}%",
    transform=ax.transAxes,
    verticalalignment="top",
    color="#FFFFFF",
    fontsize=10,
    bbox=dict(
        facecolor="#16001F",
        edgecolor="#BF00FF",
        boxstyle="square"
    )
)

poop.show()
