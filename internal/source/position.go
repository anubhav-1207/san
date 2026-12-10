import "fmt"

type Position struct{
	Line int
	Column int
	Offset int
}

func (p Position) IsValid() bool{
	return p.Offset >= 0 && p.Line > 0 && p.Column >= 0 //checks if the position is valid with conditions
}

func (p Position) String() string{
	return fmt.Sprintf("Line %d Column %d Offset %d",p.Line,p.Column,p.Offset) //kinda like the repr method in python 
}
	