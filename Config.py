import json

class Config:
    def __init__(self, stl, pitch, joints, loadCases, impactCases, passiveRegions, strengths, safetyFactor, deflectionLimit, RMm, rMm, skinThickness):
        self._stl = stl
        self._pitch = pitch
        self._joints = {jointName: dict(joint) for jointName, joint in joints.items()}
        self._loadCases = [dict(case) for case in loadCases]
        self._impactCases = [dict(case) for case in impactCases]
        self._passiveRegions = [dict(region) for region in passiveRegions]
        self._strengths = dict(strengths)
        self._safetyFactor = float(safetyFactor)
        self._deflectionLimit = None if deflectionLimit is None else float(deflectionLimit)
        self._RMm = [float(RMm(0)), float(RMm(1))]
        self._rMm = float(rMm)
        self._skinThickness = float(skinThickness)

    def toDict(self) -> dict:
        return {
            "stl" : self._stl,
            "pitch" : self._pitch,
            "joints" : self._joints,
            "loadCases" : self._loadCases,
            "impactCases" : self._impactCases,
            "passiveRegions" : self._passiveRegions,
            "strengths" : self._strengths,
            "safetyFactor" : self._safetyFactor,
            "deflectionLimit" : self._deflectionLimit,
            "RMm" : self._RMm,
            "rMm" : self._rMm,
            "skinThickness" : self._skinThickness,
        }

def loadConfig(path):
    with open(path) as file:
        return Config(**json.load(file))

