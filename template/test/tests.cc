#include <core/s-core.hh>

#include <catch2/catch_all.hpp>
// #include <rapidcheck.h>
#include <rapidcheck/catch.h>
#include <rapidcheck/gen/Predicate.h>

TEST_CASE("`SunLib::Core`") {
  rc::prop("Stuff", []() {
    RC_ASSERT(true);
  });
}
