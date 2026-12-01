#print( '<' + __name__ + ' name=\'' +   __file__ + '\'>' )

import IceRayPy

def Cells(
         P_dll
     ,P_config
    ):

    I_scale = IceRayPy.type.math.coord.Scalar3D( 2.5, 4.5, 6.1 )
    if( 'scale' in P_config ):
        I_scale = P_config[ 'scale' ]

    I_move = IceRayPy.type.math.coord.Scalar3D( 0.0001, 0.0001, 0.0001 )
    if( 'move' in P_config ):
        I_move = P_config[ 'move' ]

    I_pattern = IceRayPy.core.material.pattern.noise.Cells( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN
    tempCoord = IceRayPy.core.material.instruction.label.coord3d.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )

    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll, I_scale, tempCoord + 0 ) )
    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll,  I_move, tempCoord + 1 ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Multiply( P_dll, tempCoord + 2, tempCoord+0, point ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Addition( P_dll, tempCoord + 3, tempCoord+1, tempCoord+2 ) )

    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, tempCoord + 3 ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface


def Crackle(
      P_dll
     ,P_config
    ):
    I_pattern = IceRayPy.core.material.pattern.noise.Crackle( P_dll )

    I_scale = IceRayPy.type.math.coord.Scalar3D( 2.5, 4.5, 6.1 )
    if( 'scale' in P_config ):
        I_scale = P_config[ 'scale' ]

    I_move = IceRayPy.type.math.coord.Scalar3D( 0.0001, 0.0001, 0.0001 )
    if( 'move' in P_config ):
        I_move = P_config[ 'move' ]

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN
    tempCoord = IceRayPy.core.material.instruction.label.coord3d.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )

    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll, I_scale, tempCoord + 0 ) )
    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll,  I_move, tempCoord + 1 ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Multiply( P_dll, tempCoord + 2, tempCoord+0, point ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Addition( P_dll, tempCoord + 3, tempCoord+1, tempCoord+2 ) )

    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, tempCoord + 3 ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface


def Perlin(
      P_dll
     ,P_config
    ):
    I_scale = IceRayPy.type.math.coord.Scalar3D( 2.5, 4.5, 6.1 )
    if( 'scale' in P_config ):
        I_scale = P_config[ 'scale' ]

    I_move = IceRayPy.type.math.coord.Scalar3D( 0.0001, 0.0001, 0.0001 )
    if( 'move' in P_config ):
        I_move = P_config[ 'move' ]

    I_pattern = IceRayPy.core.material.pattern.noise.Perlin( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN
    tempCoord = IceRayPy.core.material.instruction.label.coord3d.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )

    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll, I_scale, tempCoord + 0 ) )
    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll,  I_move, tempCoord + 1 ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Multiply( P_dll, tempCoord + 2, tempCoord+0, point ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Addition( P_dll, tempCoord + 3, tempCoord+1, tempCoord+2 ) )

    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, tempCoord + 3 ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface


def Random(
      P_dll
     ,P_config
    ):

    I_pattern = IceRayPy.core.material.pattern.noise.Random( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )
    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, point ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface


def Value(
      P_dll
     ,P_config
    ):
    I_scale = IceRayPy.type.math.coord.Scalar3D( 2.5, 4.5, 6.1 )
    if( 'scale' in P_config ):
        I_scale = P_config[ 'scale' ]

    I_move = IceRayPy.type.math.coord.Scalar3D( 0.0001, 0.0001, 0.0001 )
    if( 'move' in P_config ):
        I_move = P_config[ 'move' ]

    I_pattern = IceRayPy.core.material.pattern.noise.Value( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN
    tempCoord = IceRayPy.core.material.instruction.label.coord3d.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )

    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll, I_scale, tempCoord + 0 ) )
    I_surface.append( IceRayPy.core.material.instruction.constant.Coord3D( P_dll,  I_move, tempCoord + 1 ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Multiply( P_dll, tempCoord + 2, tempCoord+0, point ) )
    I_surface.append( IceRayPy.core.material.instruction.operation.coord3d.Addition( P_dll, tempCoord + 3, tempCoord+1, tempCoord+2 ) )

    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, tempCoord + 3 ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface

def Sobol(
      P_dll
     ,P_config
    ):
    I_pattern = IceRayPy.core.material.pattern.noise.Sobol( P_dll ) #!< Not yet implemented

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )
    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, point ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface


def VDC(
      P_dll
     ,P_config
    ):
    I_pattern = IceRayPy.core.material.pattern.noise.VDC( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )
    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, point ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface

def Congruent1D(
      P_dll
     ,P_config
    ):
    I_pattern = IceRayPy.core.material.pattern.noise.Congruent1D( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )
    I_surface.append( IceRayPy.core.material.instruction.pattern.Scalar( P_dll, I_pattern, value, point ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Scalar2Color( P_dll, result, value ) )

    return I_surface

def Congruent3D(
      P_dll
     ,P_config
    ):
    I_pattern = IceRayPy.core.material.pattern.noise.Congruent3D( P_dll )

    result = IceRayPy.core.material.instruction.label.color.dynamic.RESULT
    point = IceRayPy.core.material.instruction.label.coord3d.dynamic.POINT
    value = IceRayPy.core.material.instruction.label.scalar.temp._BEGIN

    I_surface = IceRayPy.core.material.pigment.Surface( P_dll )
    I_surface.append( IceRayPy.core.material.instruction.pattern.Coord3D( P_dll, I_pattern, value, point ) )
    I_surface.append( IceRayPy.core.material.instruction.convert.Coord3D2Color( P_dll, result, value ) )

    return I_surface


#print( '</' + __name__ + ' name=\'' +   __file__ + '>' )
