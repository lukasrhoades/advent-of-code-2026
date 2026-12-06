def main():
    with open("input.txt") as file:
        hm = {}
        top3_ids = [0, 0, 0]
        top3_cts = [0, 0, 0]
        line = file.readline().strip()
        while line != "":
            cid = int(line)
            if cid not in hm.keys():
                hm[cid] = 1
            else:
                hm[cid] += 1
            if cid not in top3_ids:
                curr_min = min(top3_cts)
                if hm[cid] > curr_min:
                    idx = top3_cts.index(curr_min)
                    top3_cts[idx] = hm[cid]
                    top3_ids[idx] = cid
            else:
                idx = top3_ids.index(cid)
                top3_cts[idx] = hm[cid]
            line = file.readline().strip()
    print(top3_ids[0] * top3_ids[1] * top3_ids[2])


if __name__ == "__main__":
    main()
