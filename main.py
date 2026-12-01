# Entry program for a make.fun one-line contest.
# One sentence, 140 characters: a firmware update locks the narrator out mid-meeting.
LINE = "Sorry I missed standup — my smart lock updated its firmware at 8:55, so I spent the meeting locked outside waving at my own doorbell camera."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
