
papers_lst = ["Ali","Hamza","Ahmed"]
search_name = "Ahmed"

def find_paper(papers,name):
    for paper in papers:
            if paper == name:
                return True
    return False




result = find_paper(papers_lst,search_name)

if result:
    print("found")
else:
    print("not found")