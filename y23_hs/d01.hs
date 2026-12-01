import Data.List

getDigit1 :: String -> Int
getDigit1 line@(_:xs)
   | Just rest <- stripPrefix "1" line = 1
   | Just rest <- stripPrefix "2" line = 2
   | Just rest <- stripPrefix "3" line = 3
   | Just rest <- stripPrefix "4" line = 4
   | Just rest <- stripPrefix "5" line = 5
   | Just rest <- stripPrefix "6" line = 6
   | Just rest <- stripPrefix "7" line = 7
   | Just rest <- stripPrefix "8" line = 8
   | Just rest <- stripPrefix "9" line = 9
   | otherwise = getDigit1 xs
getDigit1 [] = 0

partA :: String -> Int
partA input = sum $ map (\line -> 10 * getDigit1 line + getDigit1 (reverse line)) (lines input)

getDigit2 :: String -> Int
getDigit2 line@(_:xs)
   | Just rest <- stripPrefix "1"     line = 1
   | Just rest <- stripPrefix "one"   line = 1
   | Just rest <- stripPrefix "eno"   line = 1
   | Just rest <- stripPrefix "2"     line = 2
   | Just rest <- stripPrefix "two"   line = 2
   | Just rest <- stripPrefix "owt"   line = 2
   | Just rest <- stripPrefix "3"     line = 3
   | Just rest <- stripPrefix "three" line = 3
   | Just rest <- stripPrefix "eerht" line = 3
   | Just rest <- stripPrefix "4"     line = 4
   | Just rest <- stripPrefix "four"  line = 4
   | Just rest <- stripPrefix "ruof"  line = 4
   | Just rest <- stripPrefix "5"     line = 5
   | Just rest <- stripPrefix "five"  line = 5
   | Just rest <- stripPrefix "evif"  line = 5
   | Just rest <- stripPrefix "6"     line = 6
   | Just rest <- stripPrefix "six"   line = 6
   | Just rest <- stripPrefix "xis"   line = 6
   | Just rest <- stripPrefix "7"     line = 7
   | Just rest <- stripPrefix "seven" line = 7
   | Just rest <- stripPrefix "neves" line = 7
   | Just rest <- stripPrefix "8"     line = 8
   | Just rest <- stripPrefix "eight" line = 8
   | Just rest <- stripPrefix "thgie" line = 8
   | Just rest <- stripPrefix "9"     line = 9
   | Just rest <- stripPrefix "nine"  line = 9
   | Just rest <- stripPrefix "enin"  line = 9
   | otherwise = getDigit2 xs
getDigit2 [] = 0

partB :: String -> Int
partB input = sum $ map (\line -> 10 * getDigit2 line + getDigit2 (reverse line)) (lines input)

main :: IO ()
main = do
    input <- readFile "d01.in"
    print $ partA input
    print $ partB input
