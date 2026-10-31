//--------------------------------------------------------------------------------------------------
//Polypuba configuration file parser.
// 
//Parses the configuration file, stores the content, and makes it available
//to the rest of the program.
//--------------------------------------------------------------------------------------------------
//This file is part of LibGen, https://github.com/dtashley/DtaPublic, and is provided
//under The Unlicense, reproduced below.
//--------------------------------------------------------------------------------------------------
//This is free and unencumbered software released into the public domain.
//
//Anyone is free to copy, modify, publish, use, compile, sell, or
//distribute this software, either in source code form or as a compiled
//binary, for any purpose, commercial or non-commercial, and by any
//means.
//
//In jurisdictions that recognize copyright laws, the author or authors
//of this software dedicate any and all copyright interest in the
//software to the public domain.We make this dedication for the benefit
//of the public at large and to the detriment of our heirs and
//successors.We intend this dedication to be an overt act of
//relinquishment in perpetuity of all present and future rights to this
//software under copyright law.
//
//THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
//EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
//MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
//IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
//OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
//ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
//OTHER DEALINGS IN THE SOFTWARE.
//
//For more information, please refer to <https://unlicense.org>
//--------------------------------------------------------------------------------------------------
#define MODULE_CONFIGFILE_CPP

#include <format>
#include <iostream>

#include "configfile.hpp"

#include "lg_cpp_cm_fio.hpp"
#include "lg_cpp_dd_parse_rdp_buf_uint8.hpp"
#include "lg_cpp_dd_parse_lex_cust_a.hpp"


/*!
 * \brief                                Appends an error, without file information or location information,
 *                                       with high severity, with a description, to a list of warnings and
 *                                       errors. The purpose of this function is to de-bulk code by eliminating
 *                                       repeated long parameter lists.
 *
 * \param[in]     in_desc                The textual description of the error.
 * \param[in,out] out_parse_warn_n_errs  The list of warnings and errors to append to.
 *
 * \reentrancyandthreadsafety            Not evaluated.
 *
 * \errorsandexceptions                  Errors or exceptions due to out of memory are possible.
 */
static void PushRptMsgHighSevNoFNoLocInfo(const std::string &in_desc, LgCppDdErrlistCdA& out_parse_warn_n_errs)
{
   LgBufUint8 unused;
      //Not used here, as there is no location information.

   //Append the error.
   out_parse_warn_n_errs.AppendFull(
                                      unused,
                                      "",
                                      "",
                                      0,
                                      0,
                                      0,
                                      LgCppDdErrlistCdASeverity::High,
                                      "",
                                      "",
                                      in_desc
                                   );
}

/*!
 * \brief                                Appends an error, without file name and file path information, with
 *                                       location information, with high severity, with a description, to a
 *                                       list of warnings and errors. The purpose of this function is to de-bulk
 *                                       code by eliminating repeated long parameter lists.
 *
 * \param[in]     in_desc                The textual description of the error.
 * \param[in]     in_buf                 The file buffer containing the file being parsed.
 * \param[in]     in_token               The token responsible for the error.
 * \param[in,out] out_parse_warn_n_errs  The list of warnings and errors to append to.
 *
 * \reentrancyandthreadsafety            Not evaluated.
 *
 * \errorsandexceptions                  Errors or exceptions due to out of memory are possible.
 */
static void PushRptMsgHighSevNoLocInfo(const std::string &in_desc,
                                       const LgBufUint8 &in_buf,
                                       const tLgCppDdParseLexCustAStruct &in_token,
                                       LgCppDdErrlistCdA& out_parse_warn_n_errs)
{
   //Append the error.
   out_parse_warn_n_errs.AppendFull(
                                      in_buf,
                                      "",
                                      "",
                                      in_token.charnum,
                                      in_token.linenum,
                                      in_token.columnnum,
                                      LgCppDdErrlistCdASeverity::High,
                                      "",
                                      "",
                                      in_desc
                                   );
}


/*!
 * \brief                       Default constructor.  Constructs a new object.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
ConfigFile::ConfigFile() noexcept
{
}


/*!
 * \brief                       Destructor.  Destroys an object.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
ConfigFile::~ConfigFile() noexcept
{
}


/*!
 * \brief                       Marks all of the elements in the array of leaf nodes.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
void ConfigFile::MarkAll(void) noexcept
{
   for (auto& element : m_nesting_and_value_recs)
   {
      element.marked = true;
   }
}


/*!
 * \brief                       Unmarks all of the elements in the array of leaf nodes.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
void ConfigFile::UnmarkAll(void) noexcept
{
   for (auto& element : m_nesting_and_value_recs)
   {
      element.marked = false;
   }
}


/*!
 * \brief                       Marks a single specific element of the array of leaf nodes.
 *
 * \param[in]  in_el_to_mark    Index (starting from [0]) of element to mark.  Indices that
 *                              are too large will result in no action by this function.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
void ConfigFile::MarkOne(size_t in_el_to_mark) noexcept
{
   if (in_el_to_mark < m_nesting_and_value_recs.size())
   {
      m_nesting_and_value_recs.at(in_el_to_mark).marked = true;
   }
   else
   {
      //Ignore attempt if index out of range.
   }
}


/*!
 * \brief                       Unmarks a single specific element of the array of leaf nodes.
 *
 * \param[in]  in_el_to_unmark  Index (starting from [0]) of element to unmark.  Indices that
 *                              are too large will result in no action by this function.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
void ConfigFile::UnmarkOne(size_t in_el_to_unmark) noexcept
{
   if (in_el_to_unmark < m_nesting_and_value_recs.size())
   {
      m_nesting_and_value_recs.at(in_el_to_unmark).marked = false;
   }
   else
   {
      //Ignore attempt if index out of range.
   }
}


/*!
 * \brief                         Marks a contingous range of the array of leaf nodes.
 *
 * \param[in]  in_el_0            Index (starting from [0]) of first element to mark.  Indices
 *                                that are too large will result in no action by this function.
 * \param[in]  in_el_n_plus_one   Index (starting from [0]) of the element one beyond the last
 *                                element to mark.  Indices that are too large will result
 *                                in no action by this function.
 *
 * \reentrancyandthreadsafety     Not evaluated.
 *
 * \errorsandexceptions           No errors or exceptions are possible.
 */
void ConfigFile::MarkRange(size_t in_el_0, size_t in_el_n_plus_one) noexcept
{
   size_t nelem;
   size_t i;

   nelem = m_nesting_and_value_recs.size();

   if (in_el_0 < nelem)  //Can't proceed if starting element is too large.
   {
      //Trim down the end of the range if it too large.  There is no point
      //in iterating when the elements don't exist.
      if (in_el_n_plus_one > nelem)
        in_el_n_plus_one = nelem;

      //Mark the range.
      for (i = in_el_0; i < in_el_n_plus_one; i++)
      {
         m_nesting_and_value_recs.at(i).marked = true;
      }
   }
}


/*!
 * \brief                         Unmarks a contingous range of the array of leaf nodes.
 *
 * \param[in]  in_el_0            Index (starting from [0]) of first element to unmark.  Indices
 *                                that are too large will result in no action by this function.
 * \param[in]  in_el_n_plus_one   Index (starting from [0]) of the element one beyond the last
 *                                element to mark.  Indices that are too large will result
 *                                in no action by this function.
 *
 * \reentrancyandthreadsafety     Not evaluated.
 *
 * \errorsandexceptions           No errors or exceptions are possible.
 */
void ConfigFile::UnmarkRange(size_t in_el_0, size_t in_el_n_plus_one) noexcept
{
    size_t nelem;
    size_t i;

    nelem = m_nesting_and_value_recs.size();

    if (in_el_0 < nelem)  //Can't proceed if starting element is too large.
    {
        //Trim down the end of the range if it too large.  There is no point
        //in iterating when the elements don't exist.
        if (in_el_n_plus_one > nelem)
            in_el_n_plus_one = nelem;

        //Mark the range.
        for (i = in_el_0; i < in_el_n_plus_one; i++)
        {
           m_nesting_and_value_recs.at(i).marked = false;
        }
    }
}


/*!
 * \brief                         Determines whether a specified element of the array of leaf nodes
 *                                is marked.
 *
 * \param[in]  in_el              Index (starting from [0]) of the element to test.  Indices
 *                                that are too large will result in no action by this function.
 * \returns                       true if the element is marked, or false otherwise.
 *
 * \reentrancyandthreadsafety     Not evaluated.
 *
 * \errorsandexceptions           No errors or exceptions are possible.
 */
bool ConfigFile::IsMarked(size_t in_el) const noexcept
{
    bool rv;

    if (in_el < m_nesting_and_value_recs.size())
    {
        rv = m_nesting_and_value_recs.at(in_el).marked;
    }
    else
    {
        rv = false;
    }

    return rv;
}


/*!
 * \brief                                Parses a list of configuration file tokens to an object-internal data
 *                                       structure consisting of an array of nesting information (enclosing
 *                                       key names, dictionary names, array names, and array subscripts) and
 *                                       the values.  The client can then retrieve this information via
 *                                       separate method calls.
 *
 * \param[in]     in_lex_token_list      The list of tokens to parse.
 * \param[in,out] out_parse_warn_n_errs  The caller provides a list of warnings and errors that this
 *                                       function will append to with any detected warnings and errors from
 *                                       the parse.  The most normal case would be for the caller to
 *                                       provide an empty list.  If any warnings or errors are appended,
 *                                       the success code (both the function's return value and *out_success)
 *                                       will be false.  At the present time, there are no warnings, and
 *                                       every detected anomaly will prevent parsing.
 * \param[out]    out_success            A pointer to return a bool that will be the same as the function's
 *                                       return value.  This pointer may legitimately be nullptr, in which
 *                                       case the pointer won't be dereferenced.
 *
 * \returns                              true if the parse was successful, or false otherwise.
 *
 * \reentrancyandthreadsafety            Not evaluated.
 *
 * \errorsandexceptions                  Errors or exceptions due to out of memory are possible.
 */
bool ConfigFile::Parse(const LgBufUint8& in_buf, const LgCppDdParseLexCustA& in_lex_token_list, LgCppDdErrlistCdA& out_parse_warn_n_errs, bool* out_success)
{
   constexpr bool debug = true;
      //true if more information should be written.
   bool rv_success = true;
      //Return value, true means success.
   enum 
   {
      PsLeftBraceRequired,
         //Initial state, and waiting for dictionary entry.  The only valid token
         //is an opening brace.
      PsIdentifierRequired,
         //A dictionary was entered.  The only valid token is an identifier representing
         //the first dictionary key name.
      PsColonRequired,
         //An identifier has been parsed representing the dictionary key name.  The only
         //valid token is a colon (':').
      PsColonParsed,
         //The colon of name:value pair has been parsed.
      PsSimpleValueParsed,
         //A simple value (integer, integer blob, quote string) was found after a colon.
         //This completes a key:value pair.
      PsCommaAfterSimpleValueParsed,
         //A comma was found after a simple value.  This indicates that the previous was
         //a key:value pair.
      PsOpenBracketAfterColonParsed,
         //A comma was found after a simple value.  This indicates that the previous was
         //a key:value pair.

   } parse_state = PsLeftBraceRequired;
                     //The major state of the parsing state machine.
   bool completion_exit_flag = false;
      //Set to true if there is a normal completion and the while() loop should
      //exit.
   bool error_exit_flag = false;
      //Set to true if an error is encountered.  All errors will result in
      //deleting the vector stack of values parsed, so that there is no possibility
      //of using an incomplete result.
   size_t cur_token_idx = 0;
      //The index of the lexical analysis token currently being examined.
   tLgCppDdParseLexCustAStruct cur_token;
      //The token currently being examined.
   size_t n_tokens = 0;
      //Number of tokens.
   std::string most_recent_key_name;
      //The name of the most recently parsed key.  Set to empty string when not relevant.
   tConfigFileObjRecord enclosure_n_value_record;
      //The set of enclosing keys, dictionaries, arrays, or array subscripts, and the value.
      //This is a staging area for what will be stacked into the object.

   if (debug)
      std::cout << "ConfigFile::Parse() entry." << std::endl;

   n_tokens = in_lex_token_list.Ntokens();

   while ((!completion_exit_flag) && (!error_exit_flag))
   {
      //Load a token.  Member function correctly handles invalid index.
      in_lex_token_list.GetTokenCopy(cur_token_idx, cur_token);

      switch (parse_state)
      {
         case PsLeftBraceRequired:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsLeftBraceRequired." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::BraceLeft)
            {
               //Token as expected.
               cur_token_idx++;
               parse_state = PsIdentifierRequired;
            }
            else
            {
               //In this state, there is only one type of token to progress.  It was not found.
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsLeftBraceRequired. Token '{' required.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsIdentifierRequired:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsIdentifierRequired." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::Identifier)
            {
               //Token as expected.
               most_recent_key_name = cur_token.tokentext;  //Save the name.
               cur_token_idx++;
               parse_state = PsColonRequired;
            }
            else
            {
               //In this state, there is only one type of token to progress.  It was not found.
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsIdentifierRequired. Identifier required.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsColonRequired:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsColonRequired." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::Colon)
            {
               //Token as expected.
               cur_token_idx++;
               parse_state = PsColonParsed;
            }
            else
            {
               //In this state, there is only one type of token to progress.  It was not found.
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsIdentifierRequired. Identifier required.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsColonParsed:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsColonParsed." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (
                       (cur_token.tokentype == LgCppDdParseCustLexATokenType::Identifier)
                       ||
                       (cur_token.tokentype == LgCppDdParseCustLexATokenType::DoubleQuotedString)
                       ||
                       (cur_token.tokentype == LgCppDdParseCustLexATokenType::IntSigned32)
                       ||
                       (cur_token.tokentype == LgCppDdParseCustLexATokenType::IntegerBlob)
                       ||
                       (cur_token.tokentype == LgCppDdParseCustLexATokenType::Blob)
                    )
            {
               //This is part of a key-value pair.  Stack the key into the path hierarchy, if there
               //is room.
               if (enclosure_n_value_record.n_nesting_level_records < MODULE_CONFIGFILE_CFGFILE_DEPTH_MAX)
               {
                  //Room exists.  Stack in the key.
                  enclosure_n_value_record.paths[enclosure_n_value_record.n_nesting_level_records].enclosure_type
                     = ConfigFileNestLevelEnclosureType::KeyName;

                  //In this case, because it is a key:value pair (rather than an array), the subscript is always 0.
                  enclosure_n_value_record.paths[enclosure_n_value_record.n_nesting_level_records].enclosure_array_subscript = 0;

                  //The key name was parsed a couple tokens earlier.
                  enclosure_n_value_record.paths[enclosure_n_value_record.n_nesting_level_records].enclosure_name = most_recent_key_name;

                  //There is now one more path element.
                  enclosure_n_value_record.n_nesting_level_records++;

                  //We no longer want the key name hanging around.
                  most_recent_key_name = "";

                  //Assign the value type.
                  if (cur_token.tokentype == LgCppDdParseCustLexATokenType::IntSigned32)
                     enclosure_n_value_record.value.val_type = ConfigFileValueType::Int32;
                  else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::IntegerBlob)
                     enclosure_n_value_record.value.val_type = ConfigFileValueType::IntBlob;
                  else
                     enclosure_n_value_record.value.val_type = ConfigFileValueType::String;

                  //Assign the string representation.  This always comes directly from the token.
                  enclosure_n_value_record.value.string_rep = cur_token.tokentext;

                  //Assign the int32 representation.  This is only meaningful if the token
                  //was parsed as a 32-bit integer.
                  if (cur_token.tokentype == LgCppDdParseCustLexATokenType::IntSigned32)
                     enclosure_n_value_record.value.int32_rep = cur_token.i32;
                  else
                     enclosure_n_value_record.value.int32_rep = 0;

                  //Marked is always false when creating.
                  enclosure_n_value_record.marked = false;

                  //Push the staging value into the object.
                  m_nesting_and_value_recs.push_back(enclosure_n_value_record);

                  //Since we've pushed in a key-value pair, we can now pop the
                  //key off the path hierarchy.  This is done by decrementing the
                  //number of path elements.
                  enclosure_n_value_record.n_nesting_level_records--;

                  //The key is no longer part of the path, so can clear it.
                  enclosure_n_value_record.paths[enclosure_n_value_record.n_nesting_level_records] = {};

                  //On to the next token.
                  cur_token_idx++;
                  parse_state = PsSimpleValueParsed;
               }
               else
               {
                  //There is no room for a new nesting level.
                  PushRptMsgHighSevNoLocInfo(
                                               "Configuration file dictionary and array maximum nesting level exceeded.",
                                               in_buf,
                                               cur_token,
                                               out_parse_warn_n_errs
                                            );

                  error_exit_flag = true;
               }
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::BraceLeft)
            {
            }
            else
            {
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsColonParsed.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsSimpleValueParsed:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsSimpleValueParsed." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::Comma)
            {
               //Token as expected.
               cur_token_idx++;
               parse_state = PsCommaAfterSimpleValueParsed;
            }
            else
            {
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsSimpleValueParsed.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsCommaAfterSimpleValueParsed:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsCommaAfterSimpleValueParsed." << std::endl;

            if (cur_token_idx >= n_tokens)
            {
               //Ran out of tokens.
               PushRptMsgHighSevNoFNoLocInfo("Prematurely exhausted tokens.", out_parse_warn_n_errs);
               error_exit_flag = true;
            }
            else if (cur_token.tokentype == LgCppDdParseCustLexATokenType::Identifier)
            {
               //Token as expected.
               most_recent_key_name = cur_token.tokentext;  //Save the name.
               cur_token_idx++;
               parse_state = PsColonRequired;
            }
            else
            {
               PushRptMsgHighSevNoLocInfo(
                                            "Unable to progress in state PsCommaAfterSimpleValueParsed.",
                                            in_buf,
                                            cur_token,
                                            out_parse_warn_n_errs
                                         );
               error_exit_flag = true;
            }
            break;
         case PsOpenBracketAfterColonParsed:
            if (debug)
               std::cout << "ConfigFile::Parse(), in state PsOpenBracketAfterColonParsed." << std::endl;
            completion_exit_flag = true;
            break;
         default:
            completion_exit_flag = true;
            break;
      }
   }

   if (error_exit_flag)
   {
      rv_success = false;
   }

   //Assign the pass-by-reference value.
   if (out_success)
      *out_success = rv_success;
 
   return rv_success;

#if 0
   bool rv_success = false;
      //Return value, true means success.
   LgCppDdParseLexCustA cust_lexer;
      //Custom lexographic analyzer.
   bool lex_success;
      //Success or failure from the lexographic analyzer.

   cust_lexer.Parse(in_buf, &lex_success, out_lex_warnings_and_errors);

#if 0
   size_t rv_err_line = 0;
      //Error line that will be returned.
   std::string rv_err_msg = "";
      //Error message, if any, that will be returned.
   bool exit_flag = false;
      //true if should exit while() loop.
   size_t cur_line = 1;
   size_t cur_parse_pos = 0;
   size_t next_parse_pos = 0;
   std::string name_buffered;
      //A name (standard identifier) buffered.
   tConfigFileObjRecord pushable_record{};

   while (!exit_flag)
   {
      switch (parse_state)
      {
         case PsInit:
         {
            if (LgPrdpBu8ParseSpcTbNoEols(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsInit: consume whitespace, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseCppComment(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsInit: consume C++ comment, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseEolAnyPfm(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsInit: consume eol, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_line++;
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseCurlyBraceLeft(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsInit: consume '{', start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
               parse_state = PsDictEntered;
            }
            else
            {
               if (debug)
               {
                  std::cout << "PsInit: unable to consume: line_no: " << cur_line << " cur_parse_pos: " << cur_parse_pos << std::endl;
               }

               exit_flag = true;
            }
         }
         break;
         case PsDictEntered:
         {
            if (LgPrdpBu8ParseSpcTbNoEols(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsDictEntered: consume whitespace, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseCppComment(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsDictEntered: consume C++ comment, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseEolAnyPfm(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsDictEntered: consume eol, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_line++;
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseStdIdentifier(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsDictEntered: consume standard identifier, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }

               name_buffered.assign((char *)(in_fc.GetBufPtr() + cur_parse_pos), next_parse_pos - cur_parse_pos);

               parse_state = PsNameParsed;
               cur_parse_pos = next_parse_pos;
            }
            else
            {
               if (debug)
               {
                  std::cout << "PsDictEntered: unable to consume: line_no: " << cur_line << " cur_parse_pos: " << cur_parse_pos << std::endl;
               }

               exit_flag = true;
            }
         }
         break;
         case PsNameParsed:
         {
            if (LgPrdpBu8ParseSpcTbNoEols(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsNameParsed: consume whitespace, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseCppComment(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsNameParsed: consume C++ comment, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseEolAnyPfm(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsNameParsed: consume eol, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }
               cur_line++;
               cur_parse_pos = next_parse_pos;
            }
            else if (LgPrdpBu8ParseColon(in_fc, cur_parse_pos, next_parse_pos, nullptr))
            {
               if (debug)
               {
                  std::cout << "PsNameParsed: consume colon, start: " << cur_parse_pos << " next:" << next_parse_pos << std::endl;
               }

               //name_buffered.assign((char*)(in_fc.GetBufPtr() + cur_parse_pos), next_parse_pos - cur_parse_pos);

               parse_state = PsColonParsed;
               cur_parse_pos = next_parse_pos;
            }
            else
            {
               if (debug)
               {
                  std::cout << "PsNameParsed: unable to consume: line_no: " << cur_line << " cur_parse_pos: " << cur_parse_pos << std::endl;
               }

               exit_flag = true;
            }
         }
         break;
         case PsColonParsed:
         {
            exit_flag = true;

         }
         break;
         default:
         {

         }
         break;
      }
   }

   out_success  = rv_success;
   out_err_line = rv_err_line;
   out_err_msg  = rv_err_msg;
#endif

   return rv_success;
#endif
}


/*!
 * \brief                       Returns the number of elements in the list of leaf nodes.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
size_t ConfigFile::Nelem(void) const noexcept
{
   size_t rv;

   rv = m_nesting_and_value_recs.size();

   return rv;
}


/*!
 * \brief                       Returns the number of elements in the list of leaf nodes
 *                              that are marked.  The number of unmarked elements can be
 *                              inferred from the total number minus the number marked.
 *
 * \reentrancyandthreadsafety   Not evaluated.
 *
 * \errorsandexceptions         No errors or exceptions are possible.
 */
size_t ConfigFile::Nmarked(void) const noexcept
{
    size_t rv = 0;

    for (const auto& element : m_nesting_and_value_recs)
    {
       if (element.marked)
          rv++;
    }

    return rv;
}


/*!
 * \brief                         Provides the caller a copy of the specified element from the list
 *                                of leaf nodes.
 *
 * \param[in]  in_el              Index (starting from [0]) of the element to provide a copy of.  Indices
 *                                that are too large will result in no action by this function.
 * \param[out] out_rec            A copy provided to the caller.  If in_el is invalid, all fields of the
 *                                copy target will be set to 0, and strings will be set to the empty string.
 * 
 *
 * \reentrancyandthreadsafety     Not evaluated.
 *
 * \errorsandexceptions           No errors or exceptions are possible.
 */
void ConfigFile::GetRecByIdx(size_t in_el, tConfigFileObjRecord& out_rec) const noexcept
{
    size_t i;

    if (in_el < m_nesting_and_value_recs.size())
   {
      //Grab a reference.
      const auto& element = m_nesting_and_value_recs.at(in_el);

      //Copy to the caller's area.
      out_rec.marked                  = element.marked;
      out_rec.n_nesting_level_records = element.n_nesting_level_records;

      //Assigning manually because unsure of C++ behavior, either for arrays or for
      //copies of objects within records.
      for (i = 0; i < MODULE_CONFIGFILE_CFGFILE_DEPTH_MAX; i++)
      {
         //out_rec.paths[i].enclosure_type    = element.paths[i].enclosure_type;
         //out_rec.paths[i].key             = element.paths[i].key;
         //out_rec.paths[i].value_string    = element.paths[i].value_string;
         //out_rec.paths[i].value_int32     = element.paths[i].value_int32;
      }
   }
   else
   {
      //Zero out the caller's area.
      out_rec.marked                  = false;
      out_rec.n_nesting_level_records = 0;

      for (i = 0; i < MODULE_CONFIGFILE_CFGFILE_DEPTH_MAX; i++)
      {
         //out_rec.paths[i].m_type       = ConfigFileNestLevelEnclosureType::Undefined;
         //out_rec.paths[i].key          = "";
         // out_rec.paths[i].value_string = "";
         //out_rec.paths[i].value_int32  = 0;
      }
   }
}


/*!
 * \brief Emits a tConfigFileNestingLevelRecord's fields to a stream, in a text format suitable for
 *        console-mode output.
 *
 * \param[in]     in_output_stream               The stream on which to output.
 * \param[in]     in_rec                         The record to emit.
 * \param[in]     in_title                       The title to use.  If the empty string is passed, no title will be
 *                                               printed.
 * \param[in]     in_emit_trailing_hline         true if a trailing horizontal line should be printed, or false
 *                                               otherwise.
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFileNestingLevelRecord_EmitToStreamText(std::ostream& in_output_stream, const tConfigFileNestingLevelRecord& in_rec, const std::string in_title, bool in_emit_trailing_hline)
{
   std::string print_formatting_string;

   //If there is a title, print it.
   if (in_title.size())
   {
      in_output_stream << in_title << std::endl;
   }

   //Enclosure type.
   ConfigFileNestLevelEnclosureType_EnumToString(in_rec.enclosure_type, print_formatting_string);
   in_output_stream << "enclosure_type: " << print_formatting_string;
   
   //Enclosure name.
   in_output_stream << ", enclosure_name: \"" << in_rec.enclosure_name << "\"";

   //Enclosure array subscript.
   in_output_stream << ", enclosure_array_subscript: " << in_rec.enclosure_array_subscript;

   //End of line.
   in_output_stream << std::endl;

   //Emit the horizontal line, if requested.
   if (in_emit_trailing_hline)
      LgCppCm_FioHlineStream(in_output_stream);
}


/*!
 * \brief Emits a tConfigFileValueRecord's fields to a stream, in a text format suitable for
 *        console-mode output.
 *
 * \param[in]     in_output_stream               The stream on which to output.
 * \param[in]     in_rec                         The record to emit.
 * \param[in]     in_title                       The title to use.  If the empty string is passed, no title will be
 *                                               printed.
 * \param[in]     in_emit_trailing_hline         true if a trailing horizontal line should be printed, or false
 *                                               otherwise.
 * 
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFileValueRecord_EmitToStreamText(std::ostream& in_output_stream, const tConfigFileValueRecord &in_rec, const std::string in_title, bool in_emit_trailing_hline)
{
   std::string formatting_string;

   if (in_title.size())
   {
      in_output_stream << in_title << std::endl;
      LgCppCm_FioHlineStream(in_output_stream);
   }

   //Value type.
   ConfigFileValueType_EnumToString(in_rec.val_type, formatting_string);
   in_output_stream << "val_type: " << formatting_string;

   //String representation of value.
   in_output_stream << ", string_rep: " << in_rec.string_rep;

   //Integer representation of value.
   in_output_stream << ", int32_rep: " << in_rec.int32_rep;

   //Newline
   in_output_stream << std::endl;

   //Emit the horizontal line, if requested.
   if (in_emit_trailing_hline)
      LgCppCm_FioHlineStream(in_output_stream);
}


/*!
 * \brief Emits a tConfigFileObjRecord's fields to a stream, in a text format suitable for
 *        console-mode output.
 *
 * \param[in]     in_output_stream               The stream on which to output.
 * \param[in]     in_rec                         The record to emit.
 * \param[in]     in_title                       The title to use.  If the empty string is passed, no title will be
 *                                               printed.
 * \param[in]     in_emit_printed_record_number  true if the record number and total number of records to emit should
 *                                               be emitted, or false otherwise.
 * \param[in]     in_printed_record_number       If in_emit_printed_record_number is true, this is the record number to
 *                                               emit.  If in_emit_printed_record_number is false, this parameter is ignored.
 * \param[in]     in_total_records_to_print      If in_emit_printed_record_number is true, this is the claimed total number
 *                                               of records to emit. If in_emit_printed_record_number is false, this parameter
 *                                               is ignored.
 * \param[in]     in_print_index                 true if the index (C-style array index) of the record should
 *                                               be emitted, or false otherwise.
 * \param[in]     in_index                       If in_print_index is true, this is the index to emit.  If in_print_index is
 *                                               false, this parameter is ignored.
 * \param[in]     in_emit_trailing_hline         true if a trailing horizontal line should be printed, or false
 *                                               otherwise.
 * 
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFileObjRecord_EmitToStreamText(std::ostream& in_output_stream, 
                                          const tConfigFileObjRecord& in_rec,
                                          const std::string &in_title, 
                                          bool in_emit_printed_record_number,
                                          size_t in_printed_record_number,
                                          size_t in_total_records_to_print,
                                          bool in_print_index,
                                          size_t in_index,
                                          bool in_emit_trailing_hline)
{
   std::string print_staging_buffer;
      //Buffer used to prepare strings for various formatted print operations.  Declared at outer scope to avoid
      //constant reconstruction.

   //If there is a title, print it.
   if (in_title.size())
   {
      in_output_stream << in_title << std::endl;
      LgCppCm_FioHlineStream(in_output_stream);
   }

   //Print the record number.
   if (in_emit_printed_record_number)
      in_output_stream << "record: " << in_printed_record_number << "/" << in_total_records_to_print;
   
   //Print the index.
   if (in_print_index)
   {
      if (in_emit_printed_record_number)
         in_output_stream << ", ";
      in_output_stream << "index: [" << in_index << "], ";
   }

   //n_nesting_level_records.
   in_output_stream << " n_nesting_level_records: " << in_rec.n_nesting_level_records << std::endl;

   //Nesting level records.
   for (size_t nl_rec_idx = 0; nl_rec_idx < MODULE_CONFIGFILE_CFGFILE_DEPTH_MAX; nl_rec_idx++)
   {
      print_staging_buffer = std::format("nesting level record [{}] ({} of {})", nl_rec_idx, nl_rec_idx+1, MODULE_CONFIGFILE_CFGFILE_DEPTH_MAX);
      ConfigFileNestingLevelRecord_EmitToStreamText(in_output_stream,
                                                    in_rec.paths[nl_rec_idx],
                                                    print_staging_buffer,
                                                    false);
   }

   //Value record.
   ConfigFileValueRecord_EmitToStreamText(in_output_stream,
                                          in_rec.value,
                                          "",
                                          false);

   //Emit the trailing horizontal line, if requested.
   if (in_emit_trailing_hline)
      LgCppCm_FioHlineStream(in_output_stream);
}


/*!
 * \brief Emits an object's list of enclosure information and values to a specifed output stream, in a text suitable for
 *        console-mode output.
 *
 * \param[in]     in_output_stream               The stream on which to output.
 * \param[in]     in_title                       The title to use.  If the empty string is passed, no title will be
 *                                               printed.
 * \param[in]     in_require_marked_or_unmarked  0 if all records should be printed, <0 if only unmarked records
 *                                               should be printed, >0 if only marked records should be printed.
 * \param[in]     in_emit_trailing_hline         true if a trailing horizontal line should be printed, or false
 *                                               otherwise.
 *
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFile::EmitListToStreamText(std::ostream& in_output_stream,
                                      const std::string in_title,
                                      int in_require_marked_or_unmarked,
                                      bool in_emit_trailing_hline)
{
   size_t n_in_list = 0;
      //Number of elements in the list.
   size_t n_to_print = 0;
      //Number of records to print.
   size_t i;
      //General iteration variable.
   size_t rec_number_printed;
      //The current record number, with respect to the selected set rather than the array index, being printed.
   std::string print_staging_buffer;
      //Buffer used to prepare strings for various formatted print operations.  Declared at outer scope to avoid
      //constant reconstruction.
 
   //Figure out how many elements in the list.  This will be used later.
   n_in_list = m_nesting_and_value_recs.size();

   //Count up the number of records to print.
   if (in_require_marked_or_unmarked == 0)
   {
      n_to_print = n_in_list;
   }
   else
   {
      for (const auto& rec : m_nesting_and_value_recs)
      {
         if (
               ((in_require_marked_or_unmarked < 0) && (!rec.marked))
               ||
               ((in_require_marked_or_unmarked > 0) && (rec.marked))
            )
         {
            n_to_print++;
         }
      }
   }

   //If there is a title, print it.
   if (in_title.size())
   {
      in_output_stream << in_title << std::endl;
      LgCppCm_FioHlineStream(in_output_stream);
   }

   if (!n_to_print)
   {
      in_output_stream << "No enclosure-value records." << std::endl;
   }
   else
   {
      //in_output_stream << "In Emit, n is: " << n_in_list << std::endl;

      rec_number_printed = 1;
      for (i = 0; i < n_in_list; i++) //Use integer index for easier access to index.
      {
         if (  
               (in_require_marked_or_unmarked == 0)
               ||
               ((in_require_marked_or_unmarked < 0) && (!m_nesting_and_value_recs[i].marked))
               ||
               ((in_require_marked_or_unmarked > 0) && (m_nesting_and_value_recs[i].marked))
            )
         {
            ConfigFileObjRecord_EmitToStreamText(in_output_stream, 
                                                 m_nesting_and_value_recs[i],
                                                 "",
                                                 true,
                                                 rec_number_printed,
                                                 n_to_print,
                                                 true,
                                                 i,
                                                 false);
            rec_number_printed++;
         }
      }
   }

   //Emit the trailing horizontal line, if requested.
   if (in_emit_trailing_hline)
      LgCppCm_FioHlineStream(in_output_stream);
}


/*!
 * \brief Maps from enumeration of type ConfigFileValueType to the text of the enumeration
 *        constant.
 *
 * \param[in]     in_type                  The enumeration constant to retrive the associated string for.
 * \param[out]    out_str                  The string associated with the enumeration constant, if "<illegal_value>"
 *                                         if the value is not valid as a type of warning/error.
 *
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFileValueType_EnumToString(const ConfigFileValueType in_type, std::string& out_str)
{
   switch (in_type)
   {
   case ConfigFileValueType::Undefined:
      out_str = "Undefined";
      break;
   case ConfigFileValueType::Int32:
      out_str = "Int32";
      break;
   case ConfigFileValueType::IntBlob:
      out_str = "IntBlob";
      break;
   case ConfigFileValueType::String:
      out_str = "String";
      break;
   default:
      out_str = "<illegal_value>";
      break;
   }
}


/*!
 * \brief Maps from enumeration of type ConfigFileNestLevelEnclosureType to the text of the enumeration
 *        constant.
 *
 * \param[in]     in_type                  The enumeration constant to retrive the associated string for.
 * \param[out]    out_str                  The string associated with the enumeration constant, if "<illegal_value>"
 *                                         if the value is not valid as a type of warning/error.
 *
 * \reentrancyandthreadsafety    Not evaluated.
 *
 * \errorsandexceptions          Out of memory is a possible exception.
 */
void ConfigFileNestLevelEnclosureType_EnumToString(const ConfigFileNestLevelEnclosureType in_type, std::string& out_str)
{
   switch (in_type)
   {
   case ConfigFileNestLevelEnclosureType::Undefined:
      out_str = "Undefined";
      break;
   case ConfigFileNestLevelEnclosureType::KeyName:
      out_str = "KeyName";
      break;
   case ConfigFileNestLevelEnclosureType::DictionaryName:
      out_str = "DictionaryName";
      break;
   case ConfigFileNestLevelEnclosureType::ArrayName:
      out_str = "ArrayName";
      break;
   case ConfigFileNestLevelEnclosureType::ArraySubscript:
      out_str = "ArraySubscript";
      break;
   default:
      out_str = "<illegal_value>";
      break;
   }
}
