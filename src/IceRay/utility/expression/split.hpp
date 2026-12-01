#ifndef Dh_DDMRM_Iceray_utility_expression_split_HPP_
 #define Dh_DDMRM_Iceray_utility_expression_split_HPP_

 // GS_DDMRM::S_IceRay::S_utility::S_expression::GC_split

#include <vector>

#include "IceRay/type/basic/char.hpp"
#include "IceRay/type/basic/size.hpp"
#include "IceRay/type/basic/string.hpp"






namespace GS_DDMRM
 {
  namespace S_IceRay
   {
    namespace S_utility
     {
      namespace S_expression
       {

        class GC_split
         {
          public:
            typedef GS_DDMRM::S_IceRay::S_type::GT_char   T_char;
            typedef GS_DDMRM::S_IceRay::S_type::GT_size   T_size;
            typedef GS_DDMRM::S_IceRay::S_type::GT_string   T_string;

            typedef std::vector< T_string >   T_token;

          public:
            GC_split( T_char const& P_separator = ';' );

          public:
            T_size F_process( T_token & P_token, T_string const& P_expression )const;
            T_size F_process( T_token& P_token, T_string const& P_expression, T_size const& P_begin, T_size const& P_end )const;

          public:
           T_char M2_delimiter;
         };

       }
     }
   }
 }

#endif
