#include <algorithm>
#include "./split.hpp"

namespace GS_DDMRM
 {
  namespace S_IceRay
   {
    namespace S_utility
     {
      namespace S_expression
       {


GC_split::GC_split( T_char const& P_delimiter )
 : M2_delimiter( P_delimiter )
 {
 }

GC_split::T_size GC_split::F_process( T_token & P_token, T_string const& P_expression )const
 {
  return F_process( P_token, P_expression, 0, P_expression.size() );
 }

GC_split::T_size GC_split::F_process( T_token& P_token, T_string const& P_expression, T_size const& P_begin, T_size const& P_end )const
 {
  P_token.clear();

  auto I_start = P_expression.begin()+ P_begin;
  auto I_end = P_expression.begin() + P_end;
  I_end   = std::find( I_start, I_end, M2_delimiter );

  while( I_end != P_expression.end() )
   {
    P_token.emplace_back( I_start, I_end );
    I_start = I_end + 1;
    I_end = std::find( I_start, P_expression.begin() + P_end, M2_delimiter );
   }

  if( I_start != P_expression.begin() + P_end )
   {
    P_token.emplace_back( I_start, P_expression.begin() + P_end );
   }

  return P_token.size();
 }





        }
      }
    }
  }
