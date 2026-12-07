def add_exp(inp, exp):
    tok = exp.split(" ")
    code = tok[0]

    if tok[2] == "at":
        coord = tok[3].split(",")
        inp[code] = {
            "solved": True,
            "coord": [int(coord[0]), int(coord[1])],
        }
    elif tok[2] == "between":
        operands = [tok[3], tok[5]]
        op = "div"
        inp[code] = {
            "solved": False,
            "operands": operands,
            "op": op,
        }
    else:
        diff = tok[2].split(",")
        operands = [tok[4], [int(diff[0]), int(diff[1])]]
        op = "add"
        inp[code] = {
            "solved": False,
            "operands": operands,
            "op": op,
        }


def div(opa, opb):
    return [
        int((opa[0] + opb[0]) / 2),
        int((opa[1] + opb[1]) / 2)
    ]


def add(opa, opb):
    return [
        opa[0] + opb[0],
        opa[1] + opb[1]
    ]


def eval_exp(inp, sym):
    exp = inp[sym]
    if exp["solved"]:
        return exp["coord"]

    if type(exp["operands"][0]) is str:
        opa = eval_exp(inp, exp["operands"][0])
    else:
        opa = exp["operands"][0]

    if type(exp["operands"][1]) is str:
        opb = eval_exp(inp, exp["operands"][1])
    else:
        opb = exp["operands"][1]

    op = exp["op"]

    op_res = None
    if op == "div":
        op_res = div(opa, opb)
    if op == "add":
        op_res = add(opa, opb)

    exp["solved"] = True
    exp["coord"] = op_res
    return op_res


inp = {}
while True:
    exp = input()
    if exp == "done":
        break
    add_exp(inp, exp)

print(eval_exp(inp, "SHOVEL"))
