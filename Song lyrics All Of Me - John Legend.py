import sys
import time

def jalanin_lirik():
    lirik = [
        ("You're crazy and I'm out of my mind", 0.10),
        ("'Cause all of me", 0.10),
        ("Loves all of you", 0.14),
        ("Love your curves and all your edges", 0.08),  
        ("All your perfect imperfections", 0.08),
        ("Give your all to me", 0.10),
        ("I'll give my all to you", 0.10),
        ("You're my end and my beginning", 0.08),
        ("Even when I lose, I'm winning", 0.085),
        ("'Cause I give you all of me", 0.13),
        ("And you give me all of you, oh-oh", 0.10),
    ]

    delay_baris = [
        2.4,  # You're crazy → 'Cause all of me
        1.2,  # 'Cause all of me → Loves all of you
        1.6,  # Loves all of you → Love your curves
        1.0,  # Love your curves → All your perfect imperfections
        1.4,  # All your perfect imperfections → Give your all to me
        1.8,  # Give your all to me → I'll give my all to you
        1.4,  # I'll give my all to you → You're my end
        1.6,  # You're my end → Even when I lose
        1.0,  # Even when I lose → 'Cause I give you all of me
        4.0,  # 'Cause I give you all → And you give me all
        2.8,  # And you give me all → Give me all of you
    ] 

    print("\nAll Of Me - John Legend")
    print("")
    time.sleep(2)

    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay_baris[i])
        print('')

    print("")    
    print("For sayang💗")

jalanin_lirik()
