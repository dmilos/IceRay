#include <iostream>
#include <iomanip>
#include <string>

#include "./IceRay/utility/expression/address.hpp"
#include "./IceRay/utility/expression/compiler.hpp"
#include "./IceRay/utility/expression/expression.hpp"
#include "./IceRay/utility/expression/instruction.hpp"
#include "./IceRay/utility/expression/library.hpp"
#include "./IceRay/utility/expression/mapper.hpp"
#include "./IceRay/utility/expression/memory.hpp"
#include "./IceRay/utility/expression/program.hpp"
#include "./IceRay/utility/expression/split.hpp"


int main( int argc, char *argv[] )
 {
 GS_DDMRM::S_IceRay::S_utility::S_expression::GC_mapper    I_mapper;
 GS_DDMRM::S_IceRay::S_utility::S_expression::GC_library   I_library;

 I_mapper.F_tie( "a", 0 );
 I_mapper.F_tie( "b", 1 );
 I_mapper.F_tie( "c", 2 );
 I_mapper.F_tie( "d", 3 );
 I_mapper.F_tie( "x", 2 );
 I_mapper.F_tie( "t", 15 );

  GS_DDMRM::S_IceRay::S_utility::S_expression::GC_compiler I_compiler( I_library, I_mapper );

  GS_DDMRM::S_IceRay::S_utility::S_expression::GC_program   I_program;

  //I_compiler.F_compile( I_program, "a" );
  //I_compiler.F_compile( I_program, "a=b" );
  //I_compiler.F_compile( I_program, "a=b;" );
  //I_compiler.F_compile( I_program, "a=b;a=b" );
  //I_compiler.F_compile( I_program, "a=b;c=d;" );
  I_compiler.F_compile( I_program, "  a = sin( x ) ; b = cos( a ) ;  t = atan2 ( a, b ) " );

  return EXIT_SUCCESS;
}
