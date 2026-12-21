class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def ue(uf):
            ug = []
            ui, uj = 0, len(uf)
            while ui < uj:
                if uf[ui].isdigit():
                    uk = ui
                    while uk < uj and uf[uk].isdigit():
                        uk += 1
                    ul = uf[ui:uk]
                    um = [set() for _ in range(len(ul) + 1)]
                    um[0].add(0)
                    for un in range(len(ul)):
                        if not um[un]:
                            continue
                        uo = 0
                        for up in range(un, min(un + 3, len(ul))):
                            uo = uo * 10 + (ord(ul[up]) - 48)
                            for ur in um[un]:
                                um[up + 1].add(ur + uo)
                    ug.append(tuple(sorted(um[-1])))
                    ui = uk
                else:
                    ug.append(uf[ui])
                    ui += 1
            return ug

        uu = ue(s1)
        uw = ue(s2)
        uy, uz = len(uu), len(uw)
        va = set()

        def vb(vc, vd, ve):
            if vc == uy and vd == uz:
                return ve == 0
            vf = (vc, vd, ve)
            if vf in va:
                return False
            va.add(vf)
            if vc < uy and isinstance(uu[vc], tuple):
                for vg in uu[vc]:
                    if vb(vc + 1, vd, ve + vg):
                        return True
                return False
            if vd < uz and isinstance(uw[vd], tuple):
                for vg in uw[vd]:
                    if vb(vc, vd + 1, ve - vg):
                        return True
                return False
            if ve == 0:
                if vc < uy and vd < uz and uu[vc] == uw[vd]:
                    return vb(vc + 1, vd + 1, 0)
                return False
            if ve > 0:
                if vd < uz:
                    return vb(vc, vd + 1, ve - 1)
                return False
            if vc < uy:
                return vb(vc + 1, vd, ve + 1)
            return False

        return vb(0, 0, 0)
