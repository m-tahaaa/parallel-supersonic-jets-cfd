SetFactory("OpenCASCADE");

If (!Exists(spacingRatio))
  spacingRatio = 2;
EndIf

D = 0.020;
S = spacingRatio*D;
exitRadius = D/2;
throatRadius = 0.009220734;
inletRadius = 0.015;
convergingHalfAngle = 30*Pi/180;
divergingHalfAngle = 15*Pi/180;
convergingLength = (inletRadius - throatRadius)/Tan(convergingHalfAngle);
divergingLength = (exitRadius - throatRadius)/Tan(divergingHalfAngle);
throatLength = 0.002;
xExit = 0;
xDivergingStart = xExit - divergingLength;
xThroatStart = xDivergingStart - throatLength;
xInlet = xThroatStart - convergingLength;

domainLength = 20*D;
domainHalfWidth = 5*D;
domainHalfHeight = 4*D;
fineSize = 0.004;
farSize = 0.012;
eps = 1e-6;

domain = newv;
Box(domain) = {0, -domainHalfWidth, -domainHalfHeight,
               domainLength, 2*domainHalfWidth, 2*domainHalfHeight};

nozzleA = newv;
Cone(nozzleA) = {xInlet, -S/2, 0,
                 convergingLength, 0, 0, inletRadius, throatRadius};
throatA = newv;
Cylinder(throatA) = {xThroatStart, -S/2, 0,
                     throatLength, 0, 0, throatRadius};
divergingA = newv;
Cone(divergingA) = {xDivergingStart, -S/2, 0,
                    divergingLength, 0, 0, throatRadius, exitRadius};
nozzleAUnion[] = BooleanUnion{ Volume{nozzleA}; Delete; }
                               { Volume{throatA, divergingA}; Delete; };
nozzleB = newv;
Cone(nozzleB) = {xInlet, S/2, 0,
                 convergingLength, 0, 0, inletRadius, throatRadius};
throatB = newv;
Cylinder(throatB) = {xThroatStart, S/2, 0,
                     throatLength, 0, 0, throatRadius};
divergingB = newv;
Cone(divergingB) = {xDivergingStart, S/2, 0,
                    divergingLength, 0, 0, throatRadius, exitRadius};
nozzleBUnion[] = BooleanUnion{ Volume{nozzleB}; Delete; }
                               { Volume{throatB, divergingB}; Delete; };

fluidVolumes[] = BooleanUnion{ Volume{domain}; Delete; }
                              { Volume{nozzleAUnion[], nozzleBUnion[]}; Delete; };

Physical Volume("fluid") = {fluidVolumes[]};

inletSurfaces[] = Surface In BoundingBox{
  xInlet-eps, -S/2-inletRadius-eps, -inletRadius-eps,
  xInlet+eps, S/2+inletRadius+eps, inletRadius+eps
};
ambientInletSurfaces[] = Surface In BoundingBox{
  xExit-eps, -domainHalfWidth-eps, -domainHalfHeight-eps,
  xExit+eps, domainHalfWidth+eps, domainHalfHeight+eps
};
wallSurfaces[] = Surface In BoundingBox{
  xInlet-eps, -S/2-inletRadius-eps, -inletRadius-eps,
  xExit+eps, S/2+inletRadius+eps, inletRadius+eps
};
wallSurfaces[] -= inletSurfaces[];
wallSurfaces[] -= ambientInletSurfaces[];
outletSurfaces[] = Surface In BoundingBox{
  domainLength-eps, -domainHalfWidth-eps, -domainHalfHeight-eps,
  domainLength+eps, domainHalfWidth+eps, domainHalfHeight+eps
};
yMinSurfaces[] = Surface In BoundingBox{
  -eps, -domainHalfWidth-eps, -domainHalfHeight-eps,
  domainLength+eps, -domainHalfWidth+eps, domainHalfHeight+eps
};
yMaxSurfaces[] = Surface In BoundingBox{
  -eps, domainHalfWidth-eps, -domainHalfHeight-eps,
  domainLength+eps, domainHalfWidth+eps, domainHalfHeight+eps
};
zMinSurfaces[] = Surface In BoundingBox{
  -eps, -domainHalfWidth-eps, -domainHalfHeight-eps,
  domainLength+eps, domainHalfWidth+eps, -domainHalfHeight+eps
};
zMaxSurfaces[] = Surface In BoundingBox{
  -eps, -domainHalfWidth-eps, domainHalfHeight-eps,
  domainLength+eps, domainHalfWidth+eps, domainHalfHeight+eps
};
farfieldSurfaces[] = outletSurfaces[];
farfieldSurfaces[] += yMinSurfaces[];
farfieldSurfaces[] += yMaxSurfaces[];
farfieldSurfaces[] += zMinSurfaces[];
farfieldSurfaces[] += zMaxSurfaces[];
Physical Surface("stagnationInlet") = {inletSurfaces[]};
Physical Surface("ambientInlet") = {ambientInletSurfaces[]};
Physical Surface("nozzleWalls") = {wallSurfaces[]};
Physical Surface("farfield") = {
  outletSurfaces[], yMinSurfaces[], yMaxSurfaces[], zMinSurfaces[], zMaxSurfaces[]
};

Field[1] = Box;
Field[1].VIn = fineSize;
Field[1].VOut = farSize;
Field[1].XMin = 0;
Field[1].XMax = 10*D;
Field[1].YMin = -S/2 - 2*D;
Field[1].YMax = S/2 + 2*D;
Field[1].ZMin = -2*D;
Field[1].ZMax = 2*D;
Field[1].Thickness = D;

Field[2] = Box;
Field[2].VIn = fineSize;
Field[2].VOut = farSize;
Field[2].XMin = xInlet;
Field[2].XMax = 0;
Field[2].YMin = -S/2 - inletRadius;
Field[2].YMax = S/2 + inletRadius;
Field[2].ZMin = -inletRadius;
Field[2].ZMax = inletRadius;
Field[2].Thickness = D;

Field[3] = Min;
Field[3].FieldsList = {1, 2};
Background Field = 3;

Mesh.CharacteristicLengthMin = fineSize;
Mesh.CharacteristicLengthMax = farSize;
Mesh.MeshSizeFromCurvature = 8;
Mesh.MeshSizeExtendFromBoundary = 1;
Mesh.MshFileVersion = 2.2;
Mesh.ElementOrder = 1;
Mesh.Algorithm3D = 10;
Mesh.Optimize = 1;
Mesh.OptimizeThreshold = 0.3;
Mesh.Smoothing = 10;
