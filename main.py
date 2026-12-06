from ipl_module import IPLAnalyzer


def main():
    try:
        app = IPLAnalyzer("matches.csv")
    except FileNotFoundError:
        print("Error: matches.csv not found.")
        return

    while True:
        print("\nIPL MATCH ANALYZER\n1.Overview 2.Teams 3.Toss 4.Venue 5.Top POM 6.H2H 7.Charts 8.Save 0.Exit")
        ch = input(">> ").strip()
        if ch not in {str(i) for i in range(9)}:
            print("Invalid input. Please enter a number from 0 to 8.")
            continue

        if ch == "0":
            print("Thank you for using IPL Match Analyzer.")
            break
        elif ch == "1":
            ov = app.overview()
            print("Shape:", ov["shape"], "| Seasons:", ov["seasons"])
            print("Dtypes:", ov["dtypes"])
            print("Missing:", ov["missing"])
        elif ch == "2":
            for t, p, w, pct in app.team_perf():
                print(f"{t}: Played={p}, Won={w}, Win%={pct:.2f}%")
        elif ch == "3":
            tot, won, lost, pct = app.toss_stats()
            print(f"Decided={tot}, Toss Won={won}, Toss Lost={lost}, Win%={pct:.2f}%")
        elif ch == "4":
            res = app.venue_stats(input("Venue: "))
            print("Venue not found." if not res else f"Matches={res[0]}, Bat1st={res[1]} ({res[2]}%), Field1st={res[3]} ({res[4]}%)")
        elif ch == "5":
            for i, (p, c) in enumerate(app.top_pom(), 1):
                print(f"{i}. {p} - {c}")
        elif ch == "6":
            t1, t2 = input("Team 1: "), input("Team 2: ")
            res = app.h2h(t1, t2)
            print("Team not found." if not res else f"Played={res[0]}, {t1}={res[1]}, {t2}={res[2]}, NoResult={res[3]}")
        elif ch == "7":
            app.charts()
        elif ch == "8":
            fname = input("File name: ").strip()
            with open(fname, "w", encoding="utf-8") as f:
                f.write(app.summary_text())
            print(f"Report saved to {fname}")


if __name__ == "__main__":
    main()
